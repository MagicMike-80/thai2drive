"""Importerer content/vanskelig_500/sporsmal_500_ferdig.json til Admin som INAKTIVE UTKAST.
Standard = tørrkjøring (rører ikke databasen). Bruk --utfor for å skrive.
Angre: python3 tools/importer_vanskelig_500.py --angre  (sletter KUN dokumenter med batch=vanskelig_500_2026-12-05 som fortsatt er active=false)
MONGO_URL og DB_NAME leses fra backend/.env (aldri skrevet ut)."""
import json, os, sys, uuid
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BATCH = "vanskelig_500_2026-12-05"
SRC = ROOT / "content/vanskelig_500/sporsmal_500_ferdig.json"
KONTROLL = ROOT / "output/vanskelig_500/KONTROLL"

def main():
    qs = json.load(open(SRC, encoding="utf-8"))
    print(f"Fil: {len(qs)} spørsmål, alle active=false: {all(q['active'] is False for q in qs)}")
    if not ({"--utfor", "--angre"} & set(sys.argv)):
        print("TØRRKJØRING – ingenting skrevet. Kjør med --utfor for å legge inn som inaktive utkast."); return
    from dotenv import load_dotenv; from pymongo import MongoClient
    load_dotenv(ROOT / "backend/.env")
    if not (os.getenv("MONGO_URL") and os.getenv("DB_NAME")): sys.exit("Mangler MONGO_URL/DB_NAME i backend/.env")
    col = MongoClient(os.environ["MONGO_URL"])[os.environ["DB_NAME"]]["questions"]
    before = col.count_documents({})
    if "--angre" in sys.argv:
        r = col.delete_many({"batch": BATCH, "active": False}); print("Fjernet utkast:", r.deleted_count); return
    if col.count_documents({"batch": BATCH}): sys.exit("Batch finnes allerede. Avbryter (ingen duplikater).")
    now = datetime.now(timezone.utc); docs = []
    for q in qs:
        d = {k: q[k] for k in ("question","options","correctOptionId","explanation","category","difficulty","tema","kilde","bildebrief","review_status","batch")}
        d.update({"id": str(uuid.uuid4()), "source_id": q["id"], "bildeUrl": "", "active": False, "schema_version": 2, "created_at": now})
        docs.append(d)
    KONTROLL.mkdir(parents=True, exist_ok=True)
    (KONTROLL / "innlagt_ider.json").write_text(json.dumps([d["id"] for d in docs]))
    col.insert_many(docs)
    print(f"Før: {before}  Etter: {col.count_documents({})}  Innlagt: {len(docs)} (alle inaktive)")
main()
