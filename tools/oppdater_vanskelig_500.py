"""Oppdaterer NOEN spørsmål i batch vanskelig_500_2026-12-05 (matcher på source_id) fra
content/vanskelig_500/sporsmal_500_ferdig.json. Rører kun alternativer (options) på de listede id-ene,
og kun dokumenter som fortsatt er active=false. Tørrkjøring er standard; --utfor skriver.
Sikkerhetskopi av gamle options lagres i output/vanskelig_500/KONTROLL/ før endring.
MONGO_URL og DB_NAME leses fra backend/.env (aldri skrevet ut)."""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BATCH = "vanskelig_500_2026-12-05"
IDS = ["VQ-02-06", "VQ-02-13", "VQ-02-27", "VQ-02-31", "VQ-05-27", "VQ-05-28"]  # useriøse feilalternativer byttet 2026-12-06
SRC = ROOT / "content/vanskelig_500/sporsmal_500_ferdig.json"
KONTROLL = ROOT / "output/vanskelig_500/KONTROLL"

def main():
    new = {q["id"]: q for q in json.load(open(SRC, encoding="utf-8")) if q["id"] in IDS}
    assert len(new) == len(IDS), "Mangler id-er i kildefilen"
    print(f"Fil: {len(new)} spørsmål skal oppdateres (kun options).")
    if "--utfor" not in sys.argv:
        print("TØRRKJØRING – ingenting skrevet. Kjør med --utfor for å oppdatere."); return
    from dotenv import load_dotenv; from pymongo import MongoClient
    load_dotenv(ROOT / "backend/.env")
    if not (os.getenv("MONGO_URL") and os.getenv("DB_NAME")): sys.exit("Mangler MONGO_URL/DB_NAME i backend/.env")
    col = MongoClient(os.environ["MONGO_URL"])[os.environ["DB_NAME"]]["questions"]
    docs = {d["source_id"]: d for d in col.find({"batch": BATCH, "source_id": {"$in": IDS}}, {"_id": 0})}
    print(f"Funnet i databasen: {len(docs)} av {len(IDS)}")
    mangler = [i for i in IDS if i not in docs]
    if mangler: sys.exit(f"Avbryter, mangler i databasen: {mangler}")
    aktive = [i for i, d in docs.items() if d.get("active") is not False]
    if aktive: sys.exit(f"Avbryter, disse er ikke lenger inaktive (kan ha elevhistorikk): {aktive}")
    KONTROLL.mkdir(parents=True, exist_ok=True)
    (KONTROLL / "options_for_oppdatering.json").write_text(json.dumps({i: {"id": d["id"], "options": d["options"], "correctOptionId": d["correctOptionId"]} for i, d in docs.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
    n = 0
    for i in IDS:
        assert new[i]["correctOptionId"] == docs[i]["correctOptionId"], f"Fasit-posisjon endret for {i}"
        n += col.update_one({"batch": BATCH, "source_id": i, "active": False}, {"$set": {"options": new[i]["options"]}}).modified_count
    print(f"Oppdatert: {n} av {len(IDS)}")
main()
