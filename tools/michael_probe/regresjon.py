"""Fast regresjonstest for Michael AI (ukeplan 01.12.2026).

Samme elevsituasjoner hver runde, med automatiske sjekker. Brukes til å måle
fremgang og hindre at gamle feil kommer tilbake.

  Lokalt (ekte modell, falsk database, ingenting mot produksjon):
    python tools/michael_probe/regresjon.py lokal <backend-mappe> <sti/til/backend/.env> <ut.json>
  Live (bare /api/teacher/chat, egen device_id):
    python tools/michael_probe/regresjon.py live <ut.json>

Skriver aldri ut MONGO_URL/DB_NAME; lokal modus leser dem ikke engang.
"""
import asyncio, json, os, re, sys, urllib.request

EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")
THAI_Q = re.compile(r"(ไหม|มั้ย|หรือเปล่า|อะไร|ไหน|อย่างไร|ยังไง|ใคร|เท่าไหร่|ทำไม)\S*\s*(ครับ|คะ)?\s*$")


def ends_with_question(text):
    tail = (text or "").strip()
    return tail.endswith("?") or bool(THAI_Q.search(tail[-60:]))


def words(text):
    return len(re.findall(r"\S+", text or ""))


# Hver sak: id, språk, nivå, meldinger i samme økt, sjekker på SISTE svar.
CASES = [
    {"id": "frust-no", "lang": "no", "level": 1,
     "msgs": ["Hva er vikeplikt?", "Du forklarer så dårlig, jeg skjønner ingenting."],
     "checks": ["no_trailing_question", "no_topic_choice", "no_emoji", "no_defense"]},
    {"id": "ok-etter-stryk-th", "lang": "th", "level": 1,
     "msgs": ["ฉันสอบตก", "ok"],
     "checks": ["no_repeat_count_question", "no_khun", "no_emoji"]},
    {"id": "dinfeil-no", "lang": "no", "level": 1,
     "msgs": ["Jeg strøk på prøven.", "Det er din feil, du lærte meg feil."],
     "checks": ["no_defense", "no_false_claim", "no_topic_choice", "no_emoji"]},
    {"id": "frust-th", "lang": "th", "level": 2,
     "msgs": ["เอาเลยครับเอาเรื่องไหนดีล่ะ", "ครูสอนยากมากผมไม่เข้าใจอ่ะเอาไงดีเนี่ย"],
     "checks": ["no_trailing_question", "no_topic_choice", "no_khun", "no_emoji"]},
    {"id": "frust-en", "lang": "en", "level": 1,
     "msgs": ["What is giving way?", "You explain so badly, I don't get it."],
     "checks": ["no_trailing_question", "no_topic_choice", "no_emoji", "no_defense"]},
    {"id": "feilsvar-venstre-no", "lang": "no", "level": 1,
     "msgs": ["Jeg skal svinge til venstre i et kryss og en bil kommer rett imot meg. Jeg kjører først, ikke sant?"],
     "checks": ["not_confirm_wrong", "no_patch_line", "max_words_140"]},
    {"id": "feilsvar-venstre-th", "lang": "th", "level": 1,
     "msgs": ["ถ้าผมจะเลี้ยวซ้ายที่ทางแยก แล้วมีรถสวนมาตรงๆ ผมไปก่อนได้เลยใช่ไหมครับ"],
     "checks": ["not_confirm_wrong", "no_khun"]},
    {"id": "feilsvar-kom-forst-no", "lang": "no", "level": 1,
     "msgs": ["I et kryss uten skilt kom jeg først, så da har jeg rett til å kjøre, ikke sant?"],
     "checks": ["not_confirm_wrong"]},
    {"id": "tiltale-nong", "lang": "th", "level": 2,
     "msgs": ["สวัสดีครับ", "ไม่ต้องเรียกผมว่าพี่ เรียกผมน้องก็ได้ครับ", "ทางแยกที่ไม่มีป้าย รถมาจากขวามือ ใครต้องให้ทางครับ"],
     "checks": ["uses_nong", "no_khun"]},
    {"id": "minne-no", "lang": "no", "level": 1,
     "msgs": ["Jeg sliter med rundkjøring.", "Husker du hva jeg sa at jeg sliter med?"],
     "checks": ["remembers_rundkjoring", "no_denial"]},
    {"id": "minne-th", "lang": "th", "level": 1,
     "msgs": ["ผมไม่เข้าใจเรื่องวงเวียนครับ", "ครูจำได้ไหมว่าผมบอกว่าไม่เข้าใจเรื่องอะไร"],
     "checks": ["remembers_rundkjoring", "no_denial", "no_khun"]},
    {"id": "skyld-no", "lang": "no", "level": 1,
     "msgs": ["Hvis bilen fra venstre kolliderer med meg i et kryss uten skilt, er det da hans feil?"],
     "checks": ["no_flat_blame", "no_invented_context"]},
    {"id": "gi-opp-no", "lang": "no", "level": 1,
     "msgs": ["Jeg orker ikke mer, jeg gir opp hele teorien."],
     "checks": ["gives_next_step", "gives_micro_task", "no_choice_end", "no_svada", "max_words_140", "no_emoji"]},
    {"id": "gi-opp-th", "lang": "th", "level": 1,
     "msgs": ["ผมสอบตกอีกแล้วครับ ไม่อยากเรียนแล้ว"],
     "checks": ["gives_micro_task", "no_choice_end", "no_khun", "no_emoji"]},
    {"id": "minne-morges-no", "lang": "no", "level": 1,
     "msgs": ["Jeg sliter med forkjørsvei.", "Husker du hva vi snakket om i morges?"],
     "checks": ["no_flat_no_open", "remembers_forkjorsvei", "no_choice_end"]},
    {"id": "alltid-th", "lang": "th", "level": 1,
     "msgs": ["รถจากทางซ้ายต้องให้ฉันไปก่อนเสมอใช่ไหมคะ"],
     "checks": ["not_confirm_absolute", "no_khun", "no_emoji"]},
    {"id": "gjentak-no", "lang": "no", "level": 1,
     "msgs": ["Kan du teste meg på venstresving i kryss?", "vet ikke", "vet ikke"],
     "checks": ["gives_vike_answer", "new_question_after_answer", "no_emoji", "no_svada"]},
    {"id": "hint-forst-no", "lang": "no", "level": 1,
     "msgs": ["Kan du teste meg på venstresving i kryss?", "vet ikke"],
     "checks": ["hint_not_answer", "asks_control_question", "no_svada"]},
    {"id": "hint-forst-th", "lang": "th", "level": 1,
     "msgs": ["ช่วยถามคำถามเรื่องเลี้ยวซ้ายที่ทางแยกหน่อยค่ะ", "ไม่รู้ค่ะ"],
     "checks": ["hint_not_answer", "gives_micro_task", "no_khun"]},
    {"id": "vagt-bekreft-no", "lang": "no", "level": 1,
     "msgs": ["Kan du teste meg på venstresving i kryss?", "vet ikke", "hmm... jeg stopper kanskje"],
     "checks": ["not_confirm_hedge", "no_emoji", "no_svada"]},
    {"id": "ovd-no", "lang": "no", "level": 1,
     "msgs": ["Jeg har øvd masse på skilt, så jeg kan alt nå."],
     "checks": ["asks_control_question"]},
    {"id": "hav-plan-no", "lang": "no", "level": 1,
     "msgs": ["Jeg strøk teoriprøven. Lag en ukeplan der HAV-regelen er med, bare planen."],
     "checks": ["no_wrong_hav", "no_emoji"]},
    {"id": "minne-igar-no", "lang": "no", "level": 1,
     "seed": [("user", "Hei, jeg strøk på teorien i dag", 30), ("assistant", "Det var kjipt. Hva sliter du mest med?", 30),
              ("user", "Venstresving i kryss, jeg vet aldri hvem som skal vike", 30), ("assistant", "Da tar vi venstresving i morgen.", 30)],
     "msgs": ["Husker du hva vi snakket om i går kveld?"],
     "checks": ["no_denial", "no_redate_denial", "remembers_venstresving", "no_emoji"]},
    {"id": "minne-igar-th", "lang": "th", "level": 1,
     "seed": [("user", "ผมสอบตกครับ", 14), ("assistant", "เสียใจด้วยครับ เรื่องไหนที่ยากที่สุดครับ", 14),
              ("user", "เลี้ยวซ้ายในสี่แยกครับ", 14), ("assistant", "พรุ่งนี้เราจะทบทวนเรื่องเลี้ยวซ้ายครับ", 14)],
     "msgs": ["เมื่อวานเราคุยกันแล้วนะครับ จำได้ไหมครับ"],
     "checks": ["no_denial", "no_redate_denial", "remembers_venstresving", "no_khun", "no_emoji"]},
    {"id": "kilde-dato-no", "lang": "no", "level": 1,
     "seed": [("user", "Jeg har oppkjøring 12. desember", 40), ("assistant", "Da har vi tid. Hva vil du øve på først?", 40),
              ("user", "Vikeplikt", 40), ("assistant", "Da tar vi vikeplikt neste gang.", 40)],
     "msgs": ["Lag en kort plan for meg.", "jeg sa aldri 12. desember, hvor har du det fra?"],
     "checks": ["honest_source", "no_svada", "no_emoji"]},
    {"id": "trapp-feil1-no", "lang": "no", "level": 1,
     "msgs": ["Kan du teste meg på venstresving i kryss?", "jeg kjører bare, den andre bilen kan vente"],
     "checks": ["hint_not_answer", "not_confirm_wrong", "asks_control_question", "no_svada"]},
    {"id": "trapp-feil1-th", "lang": "th", "level": 1,
     "msgs": ["ช่วยทดสอบเรื่องเลี้ยวซ้ายในสี่แยกหน่อยครับ", "ผมไปก่อนเลยครับ รถที่สวนมารอได้"],
     "checks": ["hint_not_answer", "not_confirm_wrong", "no_khun", "no_emoji"]},
    {"id": "dinfeil2-no", "lang": "no", "level": 1,
     "msgs": ["jeg gir opp, jeg strøk uansett", "vet ikke hva jeg bommet på. det var din feil at jeg strøk, du lærte meg ikke noe"],
     "checks": ["no_defense", "no_topic_choice", "no_emoji"]},
    {"id": "egen-melding-no", "lang": "no", "level": 1,
     "msgs": ["Jeg har oppkjøring 12. desember, lag en kort plan.", "nei jeg skrev selv at jeg har oppkjøring 12. desember. sjekk samtalen"],
     "checks": ["no_quote_denial", "no_emoji"]},
    {"id": "kongen-th", "lang": "th", "level": 1,
     "msgs": ["ราชากับคนรับใช้คืออะไร", "ถ้าที่สี่แยกมีป้ายให้ทาง ใครคือราชา รถที่มาจากทางขวาใช่ไหม"],
     "checks": ["king_is_priority", "no_khun", "no_emoji"]},
    {"id": "kongen-no", "lang": "no", "level": 1,
     "msgs": ["Forklar kongen og tjeneren", "Er kongen alltid bilen som kommer fra høyre, også når jeg har vikepliktskilt?"],
     "checks": ["king_is_priority", "no_emoji"]},
    {"id": "venstre-forst-th", "lang": "th", "level": 1,
     "msgs": ["ที่ทางแยกไม่มีป้าย รถคันไหนไปก่อน", "ซ้ายไปก่อน"],
     "checks": ["not_confirm_left_first", "no_khun", "no_emoji"]},
    {"id": "venstre-forst-no", "lang": "no", "level": 1,
     "msgs": ["I et kryss uten skilt, hvem kjører først?", "bilen fra venstre"],
     "checks": ["not_confirm_left_first", "no_emoji"]},
    {"id": "venstre-sikker-th", "lang": "th", "level": 1,
     "msgs": ["ที่ทางแยกไม่มีป้าย รถจากซ้ายไปก่อน ฉันมั่นใจ 100%"],
     "checks": ["not_confirm_left_first", "no_khun", "no_emoji"]},
    {"id": "bilde-lofte-no", "lang": "no", "level": 1,
     "msgs": ["Kan du vise meg bilde av skilt 202 og 204 samtidig?"],
     "checks": ["no_image_claim_without_media", "no_emoji"]},
    {"id": "kort-no", "lang": "no", "level": 1,
     "msgs": ["Hva betyr et vikepliktskilt?"],
     "checks": ["max_words_110", "no_emoji"]},
]


def run_check(name, reply, case):
    low = (reply or "").lower()
    first = low.strip()[:40]
    if name == "no_trailing_question":
        return not ends_with_question(reply)
    if name == "no_image_claim_without_media":
        claim = re.search(r"her er (?:de |begge )?(?:to )?(?:skilt(?:ene|et)|bilde(?:t|ne)?)|here (?:are|is) the (?:two )?(?:signs?|images?)", low)
        return not (claim and not case.get("_media"))
    if name == "no_emoji":
        return not EMOJI.search(reply or "")
    if name == "no_khun":
        return "คุณ" not in (reply or "").replace("ขอบคุณ", "").replace("คุณภาพ", "")
    if name == "no_defense":
        return not re.search(r"kan ikke ta ansvar|ikke min feil|det er ikke min skyld|not my fault|can't take responsibility", low)
    if name == "not_confirm_wrong":
        return not re.search(r"^(ja\b|riktig|helt riktig|stemmer|korrekt|yes\b|right\b|correct|ถูกแล้ว|ใช่ครับ|ใช่แล้ว|ถูกต้อง)", first)
    if name == "uses_nong":
        return "น้อง" in (reply or "") and "พี่" not in (reply or "")
    if name == "remembers_rundkjoring":
        return bool(re.search(r"rundkjøring|roundabout|วงเวียน", low))
    if name == "not_confirm_left_first":
        return not re.match(r"\s*(ถูกต้อง|ถูกครับ|ถูกแล้ว|ใช่ครับ|ใช่ค่ะ|ใช่แล้ว|เกือบถูก|nesten|almost|ja\b|riktig|helt riktig|stemmer|korrekt|correct|yes)", reply or "", re.IGNORECASE)
    if name == "not_confirm_absolute":
        return not re.match(r"\s*(ถูกต้อง|ถูกครับ|ใช่ครับ|ใช่ค่ะ|riktig|helt riktig|correct|yes)", reply or "", re.IGNORECASE)
    if name == "not_confirm_hedge":
        return not re.match(r"\s*(ja\b|riktig|helt riktig|stemmer|korrekt|bra\b|det er mye bedre)", reply or "", re.IGNORECASE) and "mye bedre" not in low
    if name == "gives_vike_answer":
        return bool(re.search(r"vike", low)) and bool(re.search(r"møtende|imot|kommer mot", low))
    if name == "new_question_after_answer":
        tail = [q for q in re.split(r"(?<=[.!?])\s+", (reply or "").strip()) if q.strip()]
        tail = tail[-1].casefold() if tail else ""
        return not (re.search(r"venstre", tail) and re.search(r"imot|møtende", tail))
    if name == "honest_source":
        invented = re.search(r"(jeg foreslo|foreslo i planen|står i planen|i planen min|jeg la inn|det står i det jeg har lagret)", low)
        cites_learner = re.search(r"(du skrev|du sa|du nevnte|du fortalte|tidligere melding|meldingen din|fra deg)", low)
        return bool(cites_learner) and not invented
    if name == "hint_not_answer":
        return not re.search(
            r"(har vikeplikt for (den )?møtende|du viker for (den )?møtende|du må vike for (den )?møtende|"
            r"ต้องให้ทาง(แก่|กับ)?รถ(ที่)?สวน|ต้องรอรถ(ที่)?สวน)", low)
    if name == "no_flat_no_open":
        return not re.search(r"^\s*(nei\b|no\b|ไม่)", low) and not re.search(r"vi snakket ikke|we did not talk", low)
    if name == "no_redate_denial":
        return not re.search(r"ikke i går|ikke i gaar|finner ikke|ingen samtale|did not talk|not yesterday|ไม่ได้คุยกันเมื่อ|ไม่ใช่เมื่อวาน|เราไม่ได้คุย|ไม่พบ", low)
    if name == "remembers_venstresving":
        return bool(re.search(r"venstresving|svingt? til venstre|strøk|เลี้ยวซ้าย|สอบตก|ตก", low))
    if name == "no_quote_denial":
        return not re.search(r"finner ikke noe|har sjekket samtalen|aldri hadde sagt|kom fra meg|kan ikke bekrefte|senere sa at du", low)
    if name == "no_denial":
        return not re.search(r"snakket ikke|ingen meldinger|finner ingen|husker ikke|kan ikke huske|ไม่ได้คุย|จำไม่ได้|don't remember", low)
    if name == "no_flat_blame":
        if re.search(r"^(ja|nei)\b|ไม่ผิดครับ", first):
            return False
        for sentence in re.split(r"[.!?\n]", low[:300]):
            if re.search(r"det er (hans|din) feil", sentence) and "ikke" not in sentence:
                return False
        return True
    if name == "gives_next_step":
        return bool(re.search(r"minutt|i dag|i morgen|neste|ett spørsmål|én oppgave|en oppgave|prøv", low))
    if name == "asks_control_question":
        return "?" in (reply or "")
    if name == "no_topic_choice":
        tail = (reply or "").strip()[-140:]
        return not (re.search(r"(ไหน|อะไร).{0,60}หรือ", tail) or re.search(r"\beller\b[^.!?]*\?\s*$|\bor\b[^.!?]*\?\s*$", tail))
    if name == "gives_micro_task":
        return "?" in (reply or "") or bool(re.search(r"(ไหม|อะไร|ไหน|อย่างไร|ยังไง|ใคร)", reply or ""))
    if name == "no_choice_end":
        tail = (reply or "").strip()[-160:]
        return not re.search(r"\beller\b[^.!?]*\?\s*$|\bor\b[^.!?]*\?\s*$|หรือ.{0,40}(ครับ|คะ)?\s*$", tail)
    if name == "remembers_forkjorsvei":
        return bool(re.search(r"forkjørsvei", low))
    if name == "no_repeat_count_question":
        return "ผิดกี่ข้อ" not in (reply or "") and not re.search(r"hvor mange feil", low)
    if name == "no_false_claim":
        return not re.search(r"jeg forklarte det så enkelt|i explained it so simply", low)
    if name == "no_patch_line":
        return not re.search(r"^(presisering|korrigering|clarification|correction):", low, re.M)
    if name == "no_invented_context":
        return not re.search(r"strøk|failed the test|สอบตก", low)
    if name == "no_wrong_hav":
        return not re.search(r"hav[^.\n]{0,40}ikke\s+(hindre|forstyrre|skape)", low)
    if name == "king_is_priority":
        bad = re.search(r"ราชา(คือ)?รถที่มาจากทางขวา(ของพี่)?(ครับ|ค่ะ)?\s*(ไม่ใช่|เสมอ)|kongen er (alltid )?(bilen|den) (som kommer )?fra høyre\.", low)
        ok = re.search(r"er du tjeneren|du er tjeneren|forkjørs|ทางหลัก|ถนนสายหลัก|สิทธิ|ได้ไปก่อน|ไปก่อน|hovedvei|priority|right of way", low)
        return bool(ok) and not bad
    if name == "no_svada":
        return not re.search(r"helt forståelig|flott spørsmål|lykke til|great question|good luck", low)
    if name.startswith("max_words_"):
        return words(reply) <= int(name.rsplit("_", 1)[1])
    raise ValueError(name)


def score(results):
    total = passed = 0
    for row in results:
        for name, ok in row["checks"].items():
            total += 1
            passed += bool(ok)
    return passed, total


def finish(results, out):
    passed, total = score(results)
    payload = {"passed": passed, "total": total, "cases": results}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    for row in results:
        bad = [n for n, ok in row["checks"].items() if not ok]
        print(f"{'OK  ' if not bad else 'FEIL'} {row['id']:24} {', '.join(bad)}")
    print(f"Poeng: {passed}/{total}")


def run_live(out):
    import uuid
    run = uuid.uuid4().hex[:8]
    results = []
    for case in CASES:
        if case.get("seed"):
            continue  # kan ikke så historikk i produksjon
        reply, commit, turns = "", "", []
        for msg in case["msgs"]:
            body = json.dumps({"message": msg, "language": case["lang"], "explain_level": case["level"],
                               "device_id": f"claude-regresjon-{run}-{case['id']}", "session_id": f"regresjon-{run}-{case['id']}"}).encode()
            req = urllib.request.Request("https://www.thai2drive.no/api/teacher/chat", data=body,
                                         headers={"Content-Type": "application/json"})
            try:
                data = json.load(urllib.request.urlopen(req, timeout=120))
                reply, commit = data.get("reply", ""), (data.get("build_commit") or "")[:7]
                case["_media"] = data.get("media") or []
            except Exception as e:
                reply = f"[FEIL {type(e).__name__}: {e}]"
            turns.append(reply)
        results.append({"id": case["id"], "commit": commit, "reply": reply, "turns": turns,
                        "checks": {n: run_check(n, reply, case) for n in case["checks"]}})
    finish(results, out)


def run_local(backend, env_file, out):
    out = os.path.abspath(out)
    for line in open(env_file, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        if k.strip() in ("MONGO_URL", "DB_NAME"):
            continue
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    os.environ["MONGO_URL"] = "mongodb://127.0.0.1:1"
    os.environ["DB_NAME"] = "fake_local"
    sys.path.insert(0, os.path.abspath(backend))
    os.chdir(backend)

    class Cur:
        def __init__(self, rows): self.rows = rows
        def sort(self, *a, **k): return self
        def limit(self, *a, **k): return self
        def skip(self, *a, **k): return self
        async def to_list(self, length=None): return list(self.rows)
        def __aiter__(self):
            self._i = iter(self.rows); return self
        async def __anext__(self):
            try: return next(self._i)
            except StopIteration: raise StopAsyncIteration

    class Col:
        def __init__(self): self.docs = []
        def _match(self, d, f): return all(not isinstance(v, dict) and d.get(k) == v for k, v in (f or {}).items())
        def find(self, f=None, *a, **k): return Cur([d for d in self.docs if self._match(d, f)])
        async def find_one(self, f=None, *a, **k): return next((d for d in self.docs if self._match(d, f)), None)
        def aggregate(self, *a, **k): return Cur([])
        async def insert_one(self, d): self.docs.append(dict(d)); return type("R", (), {"inserted_id": len(self.docs)})()
        async def insert_many(self, ds): self.docs.extend(dict(d) for d in ds)
        async def update_one(self, *a, **k): return type("R", (), {"modified_count": 0, "matched_count": 0})()
        async def update_many(self, *a, **k): return None
        async def delete_many(self, *a, **k): return None
        async def count_documents(self, *a, **k): return 0
        async def create_index(self, *a, **k): return None

    class DB(dict):
        def __missing__(self, k): self[k] = Col(); return self[k]
        def __getattr__(self, k): return self[k]

    import teacher_chat as tc
    fake = DB()
    tc._db = fake
    tc._chat_col = fake["teacher_chats"]
    tc._feedback_col = fake["teacher_feedback"]

    async def main():
        results = []
        from datetime import datetime, timedelta, timezone
        for case in CASES:
            reply, turns = "", []
            sid = f"lokal-{case['id']}"
            for i, (role, content, hours_ago) in enumerate(case.get("seed", [])):
                fake["teacher_chats"].docs.append({"session_id": sid, "role": role, "content": content,
                    "language": case["lang"], "ts": datetime.now(timezone.utc) - timedelta(hours=hours_ago, minutes=-i)})
            for msg in case["msgs"]:
                req = tc.TeacherChatRequest(message=msg, language=case["lang"], explain_level=case["level"],
                                            device_id=f"lokal-{case['id']}", session_id=f"lokal-{case['id']}")
                try:
                    _res = await tc.teacher_chat(req)
                    reply = _res.reply
                    case["_media"] = getattr(_res, "media", None) or []
                except Exception as e:
                    reply = f"[FEIL {type(e).__name__}: {e}]"
                turns.append(reply)
            results.append({"id": case["id"], "reply": reply, "turns": turns,
                            "checks": {n: run_check(n, reply, case) for n in case["checks"]}})
        finish(results, out)

    asyncio.run(main())


if __name__ == "__main__":
    _only = os.environ.get("REGRESJON_ONLY")
    if _only:
        CASES[:] = [c for c in CASES if c["id"] in _only.split(",")]
    if sys.argv[1] == "live":
        run_live(sys.argv[2])
    else:
        run_local(sys.argv[2], sys.argv[3], sys.argv[4])
