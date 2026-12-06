"""Aktiverer batch vanskelig_500_2026-12-05 (active=true) etter Michaels GODKJENT (2026-12-06: «godkjent til allt»).
1) Oppdaterer først de 6 rettede spørsmålene (kun options, kun mens active=false).
2) Aktiverer alle inaktive dokumenter i batchen. Kan angres med --angre (setter tilbake active=false for batchen).
Tørrkjøring er standard; --utfor skriver. Sikkerhetskopi: output/vanskelig_500/KONTROLL/.
MONGO_URL og DB_NAME leses fra backend/.env (aldri skrevet ut)."""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BATCH = "vanskelig_500_2026-12-05"
FIX = ["VQ-02-06", "VQ-02-13", "VQ-02-27", "VQ-02-31", "VQ-05-27", "VQ-05-28"]
SRC = ROOT / "content/vanskelig_500/sporsmal_500_ferdig.json"
KONTROLL = ROOT / "output/vanskelig_500/KONTROLL"

def main():
    ny = {q["id"]: q for q in json.load(open(SRC, encoding="utf-8"))}
    from dotenv import load_dotenv; from pymongo import MongoClient
    load_dotenv(ROOT / "backend/.env")
    if not (os.getenv("MONGO_URL") and os.getenv("DB_NAME")): sys.exit("Mangler MONGO_URL/DB_NAME i backend/.env")
    col = MongoClient(os.environ["MONGO_URL"])[os.environ["DB_NAME"]]["questions"]
    tot = col.count_documents({"batch": BATCH}); akt = col.count_documents({"batch": BATCH, "active": True})
    print(f"Batch {BATCH}: {tot} i databasen, {akt} aktive, {tot-akt} inaktive")
    utfor = "--utfor" in sys.argv
    if "--angre" in sys.argv:
        print(f"ANGRE: setter {akt} aktive tilbake til inaktive" + ("" if utfor else " (TØRRKJØRING)"))
        if utfor: print("Endret:", col.update_many({"batch": BATCH}, {"$set": {"active": False}}).modified_count)
        return
    if tot != 500: sys.exit(f"Avbryter: forventet 500 i batchen, fant {tot}")
    docs = {d["source_id"]: d for d in col.find({"batch": BATCH, "source_id": {"$in": FIX}}, {"_id": 0})}
    if len(docs) != len(FIX): sys.exit("Avbryter: mangler rettede spørsmål i databasen")
    for i in FIX: assert ny[i]["correctOptionId"] == docs[i]["correctOptionId"], f"Fasit endret {i}"
    print(f"Plan: oppdatere options på {len(FIX)} + aktivere {tot-akt} spørsmål.")
    if not utfor: print("TØRRKJØRING – ingenting skrevet. Kjør med --utfor."); return
    KONTROLL.mkdir(parents=True, exist_ok=True)
    (KONTROLL / "options_for_oppdatering.json").write_text(json.dumps({i: {"id": d["id"], "options": d["options"]} for i, d in docs.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(col.update_one({"batch": BATCH, "source_id": i}, {"$set": {"options": ny[i]["options"]}}).modified_count for i in FIX)
    m = col.update_many({"batch": BATCH, "active": False}, {"$set": {"active": True}}).modified_count
    print(f"Options oppdatert: {n}. Aktivert: {m}. Aktive i batchen nå: {col.count_documents({'batch': BATCH, 'active': True})}")
main()
