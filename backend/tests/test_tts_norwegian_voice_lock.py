"""Norwegian must never fall back to a foreign voice (Google); stability is env-tunable.

Calls the route function directly (no TestClient/middleware, no real audio archive).
"""
import asyncio
import json
import sys
from pathlib import Path

import httpx
import pytest
from fastapi import HTTPException
from starlette.requests import Request

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import server  # noqa: E402

AUDIO = (Path(__file__).resolve().parents[1] / "public_assets" / "flashcard_flip.mp3").read_bytes()


@pytest.fixture(autouse=True)
def _isolated(monkeypatch, tmp_path):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "test-elevenlabs-key")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-google-key")
    for name in (
        "ELEVENLABS_MODEL_ID", "ELEVENLABS_VOICE_ID", "ELEVENLABS_NO_VOICE_ID",
        "ELEVENLABS_VOICE_ID_NO", "ELEVENLABS_NO_STABILITY",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(server, "_TTS_PROVIDER_STATE", {})
    monkeypatch.setattr(server, "_tts_cache_path", lambda provider, voice, lang, text: str(tmp_path / "x.mp3"))

    async def miss(*args, **kwargs):
        return False

    async def noop(*args, **kwargs):
        return None

    monkeypatch.setattr(server, "_tts_cached_audio", miss)
    monkeypatch.setattr(server, "_tts_archive_audio", noop)


def _mock(monkeypatch, handle):
    original_client = httpx.AsyncClient
    monkeypatch.setattr(
        httpx, "AsyncClient", lambda **kwargs: original_client(transport=httpx.MockTransport(handle))
    )


def _request():
    return Request({"type": "http", "method": "GET", "headers": [], "query_string": b"", "path": "/api/tts"})


def test_norwegian_never_uses_google_when_elevenlabs_fails(monkeypatch):
    hosts = []

    def handle(request):
        hosts.append(request.url.host)
        assert request.url.host == "api.elevenlabs.io", "Google must not be called for Norwegian"
        return httpx.Response(503, text="temporarily unavailable")

    _mock(monkeypatch, handle)
    with pytest.raises(HTTPException) as err:
        asyncio.run(server.text_to_speech(_request(), text="Norsk feiltest", lang="no"))
    assert err.value.status_code == 503
    assert hosts == ["api.elevenlabs.io"]


def test_thai_still_has_google_fallback(monkeypatch):
    hosts = []

    def handle(request):
        hosts.append(request.url.host)
        if request.url.host == "api.elevenlabs.io":
            return httpx.Response(503, text="temporarily unavailable")
        import base64
        return httpx.Response(200, json={"audioContent": base64.b64encode(AUDIO).decode()})

    _mock(monkeypatch, handle)
    response = asyncio.run(server.text_to_speech(_request(), text="Thai fallback", lang="th"))
    assert response.status_code == 200
    assert hosts == ["api.elevenlabs.io", "texttospeech.googleapis.com"]


def test_norwegian_stability_can_be_tuned_from_environment(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_NO_STABILITY", "1.0")
    seen = []

    def handle(request):
        seen.append(json.loads(request.content))
        return httpx.Response(200, content=AUDIO)

    _mock(monkeypatch, handle)
    asyncio.run(server.text_to_speech(_request(), text="Stabilitetstest", lang="no"))
    assert seen[0]["voice_settings"]["stability"] == 1.0


def test_norwegian_default_stability_is_unchanged(monkeypatch):
    seen = []

    def handle(request):
        seen.append(json.loads(request.content))
        return httpx.Response(200, content=AUDIO)

    _mock(monkeypatch, handle)
    asyncio.run(server.text_to_speech(_request(), text="Standardtest", lang="no"))
    assert seen[0]["voice_settings"]["stability"] == 0.5
