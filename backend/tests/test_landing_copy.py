"""Unit checks for the public landing copy.

These tests do not touch the network, MongoDB, Stripe or any production
endpoint. They guard the specific claims that were corrected after the
December 2026 trust review.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

import landing  # noqa: E402


def _render(lang: str = "no") -> str:
    return landing.build_landing_page("", "", "", lang)


def test_no_unverified_image_claim():
    html = _render("no")
    assert "2 000 spørsmål med bilder" not in html
    assert "1 200+ spørsmål med bilde" in html
    # 2000 is a goal, not a fact (CLAUDE.md §3): no claim in any language/meta.
    import re
    for lang in ("th", "no", "en"):
        stripped = _render(lang).replace("w3.org/2000", "")
        assert not re.search(r"2[ ,]000", stripped), lang


def test_no_fake_online_or_video_placeholder():
    html = _render("no")
    assert "Online nå" not in html
    assert "VIDEO PLACEHOLDER" not in html


def test_exam_is_not_presented_as_svv_affiliated():
    html = _render("no")
    assert "ikke tilknyttet Statens vegvesen" in html


def test_reviews_are_attributed_to_the_instructor():
    html = _render("no")
    assert "5.0 på Google for Michael som lærer" in html
    assert "Ikke appens vurdering" in html


def test_all_three_languages_render():
    for lang in ("th", "no", "en"):
        html = _render(lang)
        assert len(html) > 10_000


def test_no_cjk_characters_in_any_language():
    import re
    for lang in ("th", "no", "en"):
        assert not re.search(r"[一-鿿]", _render(lang)), lang


def test_no_fabricated_review_counts_or_relative_dates():
    import re
    html = _render("no")
    assert "\U0001F44D" not in html
    assert not re.search(r"(siden|ago|ที่แล้ว) • Google", html)


def test_norwegian_blocks_have_no_english_review_tag():
    assert 'data-lang="no">First attempt' not in _render("no")
