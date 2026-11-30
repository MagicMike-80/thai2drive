"""Student journey memory: Michael remembers each student across sessions.

Pure functions plus two thin DB helpers that take the collection as an argument
(no module-level DB, so it is testable offline). Stores only short facts, never
raw conversations, and never invents biography or numbers.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Optional

_TOPIC_WORDS = (
    "vikeplikt", "høyreregel", "rundkjøring", "forkjørsvei", "stopplengde", "skilt",
    "kryss", "venstresving", "fotgjenger", "tåke", "glatt", "promille", "hastighet",
    "sikkerhetskontroll", "mørkekjøring", "lys", "parkering",
)
_FAIL_PATTERNS = (r"\bstrøk\b", r"\bstryk\b", r"\bfailed\b", r"\bfailed my\b", r"สอบตก", r"สอบไม่ผ่าน")
_GIVE_UP_PATTERNS = (r"orker ikke", r"gi opp", r"giver opp", r"i give up", r"can't be bothered",
                     r"อยากเลิก", r"ไม่ไหว", r"เลิกเรียน")
_PHASES = ("teoriprøve", "grunnkurs", "øvelseskjøring", "sikkerhetskurs", "oppkjøring", "førerprøve")
_PHASE_LABEL = {"førerprøve": "oppkjøring", "teoriprøve": "teoriprøve"}
_MONTHS = "januar|februar|mars|april|mai|juni|juli|august|september|oktober|november|desember"
_DATE_RE = re.compile(rf"(?<!\d)(\d{{1,2}}\.?\s?(?:{_MONTHS})|\d{{1,2}}\.\d{{1,2}}(?:\.\d{{2,4}})?)", re.I)
_MAX_TOPICS = 5
_MAX_FIELD = 160


def student_key(user_id: Optional[str], device_id: Optional[str]) -> Optional[str]:
    if user_id:
        return f"user:{user_id}"
    if device_id:
        return f"device:{device_id}"
    return None


def time_since_phrase(prev: datetime, now: datetime, lang: str) -> str:
    if prev.tzinfo is None:
        prev = prev.replace(tzinfo=timezone.utc)
    seconds = max(0, int((now - prev).total_seconds()))
    minutes, hours, days = seconds // 60, seconds // 3600, seconds // 86400
    if hours < 1:
        return {"no": "for noen minutter siden", "en": "a few minutes ago",
                "th": "เมื่อสักครู่"}.get(lang, "for noen minutter siden")
    if hours < 24:
        n = hours
        return {"no": f"{n} {'time' if n == 1 else 'timer'} siden",
                "en": f"{n} hour{'s' if n != 1 else ''} ago",
                "th": f"{n} ชั่วโมงที่แล้ว"}.get(lang, f"{n} timer siden")
    n = days
    return {"no": f"{n} {'dag' if n == 1 else 'dager'} siden",
            "en": f"{n} day{'s' if n != 1 else ''} ago",
            "th": f"{n} วันที่แล้ว"}.get(lang, f"{n} dager siden")


def _last_question(text: str) -> str:
    sentences = re.findall(r"[^.!?\n]*\?", text or "")
    return sentences[-1].strip()[:_MAX_FIELD] if sentences else ""


def update_journey(journey: Optional[dict], user_msg: str, reply: str, lang: str, now: datetime) -> dict:
    j = dict(journey or {})
    topics = list(j.get("topics") or [])
    low = (user_msg or "").lower()
    for word in _TOPIC_WORDS:
        if word in low:
            if word in topics:
                topics.remove(word)
            topics.append(word)
    j["topics"] = topics[-_MAX_TOPICS:]
    if any(re.search(p, low) for p in _FAIL_PATTERNS):
        j["failed_exam"] = True
    if any(re.search(p, low) for p in _GIVE_UP_PATTERNS):
        j["gave_up"] = True
    for ph in _PHASES:
        if ph in low:
            j["phase"] = _PHASE_LABEL.get(ph, ph)
    m = _DATE_RE.search(user_msg or "")
    if m and any(w in low for w in ("prøve", "oppkjøring", "eksamen", "førerprøve")):
        j["exam_hint"] = m.group(1)[:40]
    question = _last_question(reply)
    if question:
        j["open_question"] = question
    j["last_seen"] = now
    j["lang"] = lang
    return j


_RULES = {
    "no": (
        "Regler for oppfølging (følg dem alltid):\n"
        "- Ikke anta at eleven har et resultatark. Spør kort: «Hva husker du at du bommet på?»\n"
        "- Når eleven sier at de strøk: vær rolig, spør hva de husker, og avtal konkret hva dere gjør neste gang.\n"
        "- Når eleven vil gi opp: gi én liten oppgave under to minutter, eller la dem stoppe. Avtal alltid når dere tar det neste.\n"
        "- Svar kort, maks fire setninger og ett spørsmål. Situasjon først, paragraf etterpå.\n"
        "- Bruk bare tid og fakta som står her. Finn aldri på hva som skjedde, og aldri på fakta om Michael."
    ),
    "th": (
        "กฎการติดตามผล (ทำตามเสมอ):\n"
        "- อย่าสมมติว่าผู้เรียนมีใบผลสอบ ให้ถามสั้นๆ ว่า พี่จำได้ไหมว่าผิดเรื่องอะไร\n"
        "- เมื่อผู้เรียนสอบตก ให้ใจเย็น ถามว่าจำอะไรได้ แล้วนัดชัดเจนว่าครั้งหน้าทำอะไร\n"
        "- เมื่อผู้เรียนอยากเลิก ให้ทำแบบฝึกเล็กๆ ไม่เกินสองนาที หรือให้พักได้ แล้วนัดเสมอว่าจะคุยกันอีกเมื่อไร\n"
        "- ตอบสั้น ไม่เกินสี่ประโยค ถามหนึ่งข้อ สถานการณ์ก่อน กฎหมายทีหลัง\n"
        "- ใช้เฉพาะเวลาและข้อเท็จจริงที่ระบุไว้ที่นี่ ห้ามแต่งเรื่อง และห้ามแต่งข้อมูลเกี่ยวกับไมเคิล"
    ),
    "en": (
        "Follow-up rules (always follow):\n"
        "- Do not assume the student has a result sheet. Ask briefly what they remember getting wrong.\n"
        "- When the student says they failed: stay calm, ask what they remember, and agree on a concrete next step.\n"
        "- When the student wants to give up: offer one task under two minutes, or let them stop. Always agree when you talk next.\n"
        "- Keep answers to four sentences and one question. Situation first, law paragraph after.\n"
        "- Use only the time and facts stated here. Never invent what happened, and never invent facts about Michael."
    ),
}

_HEAD = {
    "no": "━━━ ELEVENS REISE (ekte lagret minne, bruk naturlig, ikke sitér ordrett) ━━━",
    "th": "━━━ เส้นทางของผู้เรียน (ความจำที่บันทึกไว้จริง ใช้อย่างเป็นธรรมชาติ ไม่ต้องอ้างคำต่อคำ) ━━━",
    "en": "━━━ STUDENT JOURNEY (real stored memory, use naturally, do not quote) ━━━",
}
_LABELS = {
    "no": ("Sist snakket vi sammen", "Temaer", "Siste åpne spørsmål", "Eleven har sagt at de strøk.",
           "Eleven ga opp sist: lag en liten avtale om retur."),
    "th": ("คุยกันครั้งล่าสุด", "หัวข้อ", "คำถามที่ค้างอยู่", "ผู้เรียนบอกว่าสอบตก",
           "ครั้งก่อนผู้เรียนอยากเลิก: นัดกลับมาเรียนต่ออย่างชัดเจน"),
    "en": ("Last spoke", "Topics", "Last open question", "The student said they failed.",
           "The student wanted to give up last time: make a small agreement to return."),
}


_NOW_ALERT = {
    "no": {
        "fail": "NÅ: Eleven sier i denne meldingen at de strøk. Aldri nevn resultatark. Svar kort: vær rolig, still nøyaktig dette ene spørsmålet: «Hva husker du at du bommet på?», og avslutt med: «Vi tar det først i morgen.» Ikke forklar regler ennå.",
        "give_up": "NÅ: Eleven sier i denne meldingen at de vil gi opp. Svar kort (maks tre setninger), gi én liten oppgave under to minutter eller la dem stoppe, og avtal når dere tar det neste. Ikke forklar regler først.",
    },
    "th": {
        "fail": "ตอนนี้: ผู้เรียนบอกในข้อความนี้ว่าสอบตก อย่าเริ่มสอนทฤษฎีทันที ใจเย็น ถามว่าจำอะไรได้ แล้วนัดชัดเจนว่าครั้งหน้าทำอะไร",
        "give_up": "ตอนนี้: ผู้เรียนบอกในข้อความนี้ว่าอยากเลิก ตอบสั้นๆ ไม่เกินสามประโยค ให้แบบฝึกเล็กๆ ไม่เกินสองนาทีหรือให้พักได้ และนัดว่าจะคุยกันอีกเมื่อไร อย่าอธิบายกฎก่อน",
    },
    "en": {
        "fail": "NOW: In this message the student says they failed. Do not jump into theory. Stay calm, ask what they remember, and agree on a concrete next step.",
        "give_up": "NOW: In this message the student wants to give up. Answer in at most three sentences, offer one task under two minutes or let them stop, and agree when you talk next. Do not explain rules first.",
    },
}


def _current_alert(user_msg: str, lang: str) -> str:
    low = (user_msg or "").lower()
    texts = _NOW_ALERT.get(lang, _NOW_ALERT["no"])
    if any(re.search(p, low) for p in _GIVE_UP_PATTERNS):
        return texts["give_up"]
    if any(re.search(p, low) for p in _FAIL_PATTERNS):
        return texts["fail"]
    return ""


_PH_LABELS = {
    "no": ("Fase (sagt av eleven)", "Prøvedato (sagt av eleven)"),
    "th": ("ขั้นตอน (ผู้เรียนบอก)", "วันสอบ (ผู้เรียนบอก)"),
    "en": ("Phase (said by the student)", "Exam date (said by the student)"),
}


def render_journey_block(journey: Optional[dict], now: datetime, lang: str, user_msg: str = "") -> str:
    l = lang if lang in _RULES else "no"
    lines = [_HEAD[l]]
    if journey and journey.get("last_seen"):
        last, topics_l, open_l, failed, gave_up = _LABELS[l]
        lines.append(f"- {last}: {time_since_phrase(journey['last_seen'], now, l)}")
        if journey.get("topics"):
            lines.append(f"- {topics_l}: {', '.join(journey['topics'])}")
        if journey.get("phase"):
            lines.append(f"- {_PH_LABELS[l][0]}: {journey['phase']}")
        if journey.get("exam_hint"):
            lines.append(f"- {_PH_LABELS[l][1]}: {journey['exam_hint']}")
        if journey.get("open_question"):
            lines.append(f"- {open_l}: {journey['open_question']}")
        if journey.get("failed_exam"):
            lines.append(f"- {failed}")
        if journey.get("gave_up"):
            lines.append(f"- {gave_up}")
    lines.append(_RULES[l])
    alert = _current_alert(user_msg, l)
    if alert:
        lines.append(alert)
    lines.append("━" * 40)
    return "\n" + "\n".join(lines)


async def load_journey(col, key: Optional[str]) -> Optional[dict]:
    if not key:
        return None
    try:
        doc = await col.find_one({"_id": key})
    except Exception:
        return None
    return doc


async def save_journey(col, key: Optional[str], journey: dict) -> None:
    if not key:
        return
    try:
        await col.update_one({"_id": key}, {"$set": journey}, upsert=True)
    except Exception:
        pass
