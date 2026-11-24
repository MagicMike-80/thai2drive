"""Deaktiver spørsmål fra en CSV-liste (active=false). Sletter ALDRI.

Standard er TØRRKJØRING: leser databasen og viser hva som ville skjedd. Ingenting skrives.
Skriving krever både --apply og --bekreft <antall IDer i listen>.
Før skriving lagres en sikkerhetskopi av de berørte dokumentene (kun feltene som endres)
slik at det kan angres med --gjenopprett <sikkerhetskopi.json>.

Krever miljøvariablene MONGO_URL og DB_NAME (settes av den som kjører, aldri i chat/fil).
Listen må ha kolonnen question_id. Michael må ha skrevet GODKJENT for den konkrete listen.

Eksempler:
  python tools/deaktiver_fra_liste.py liste.csv                       # tørrkjøring
  python tools/deaktiver_fra_liste.py liste.csv --apply --bekreft 26  # skriv
  python tools/deaktiver_fra_liste.py --gjenopprett backup-...json    # angre
"""
import argparse
import csv
import datetime
import json
import os
import sys


def last_env():
    """Fyll inn MONGO_URL/DB_NAME fra backend/.env hvis de ikke allerede er satt. Skriver aldri ut verdiene."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend", ".env")
    if not os.path.exists(p):
        return
    for linje in open(p, encoding="utf-8-sig"):
        linje = linje.strip()
        if linje.startswith("export "):
            linje = linje[7:]
        if "=" in linje and not linje.startswith("#"):
            k, v = linje.split("=", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k in ("MONGO_URL", "DB_NAME") and v and not os.environ.get(k):
                os.environ[k] = v


def kobl():
    last_env()
    url, db = os.environ.get("MONGO_URL"), os.environ.get("DB_NAME")
    if not url or not db:
        sys.exit("MONGO_URL og DB_NAME må være satt i miljøet. Avbryter uten å gjøre noe.")
    from pymongo import MongoClient
    return MongoClient(url, serverSelectionTimeoutMS=15000)[db]["questions"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("liste", nargs="?")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--bekreft", type=int)
    ap.add_argument("--grunn", default="Fjernet etter Michaels godkjenning (skjermbilde fra annen app / for mange like bilder)")
    ap.add_argument("--gjenopprett")
    a = ap.parse_args()

    if a.gjenopprett:
        col = kobl()
        data = json.load(open(a.gjenopprett, encoding="utf-8"))
        n = 0
        for d in data["dokumenter"]:
            col.update_one({"id": d["id"]}, {"$set": {"active": d["active_for"]}, "$unset": {"deactivated_at": "", "deactivated_reason": "", "deactivated_by": ""}})
            n += 1
        print(f"Gjenopprettet active for {n} spørsmål.")
        return

    if not a.liste:
        sys.exit("Oppgi en CSV-liste.")
    ids = []
    for r in csv.DictReader(open(a.liste, encoding="utf-8-sig")):
        i = (r.get("question_id") or "").strip()
        if i and i not in ids:
            ids.append(i)
    print(f"Liste: {len(ids)} unike spørsmål-ID-er")

    col = kobl()
    docs = {d["id"]: d for d in col.find({"id": {"$in": ids}}, {"_id": 0, "id": 1, "active": 1, "category": 1, "bildeUrl": 1})}
    mangler = [i for i in ids if i not in docs]
    aktive = [i for i in ids if i in docs and docs[i].get("active") is not False]
    alt_av = [i for i in ids if i in docs and docs[i].get("active") is False]
    print(f"  finnes i databasen: {len(docs)}   mangler: {len(mangler)}   allerede inaktive: {len(alt_av)}   vil deaktiveres: {len(aktive)}")
    for i in mangler[:10]:
        print("  MANGLER:", i)

    if not a.apply:
        print("TØRRKJØRING. Ingenting er endret. Bruk --apply --bekreft", len(aktive), "for å skrive.")
        return
    if a.bekreft != len(aktive):
        sys.exit(f"--bekreft må være lik antallet som deaktiveres ({len(aktive)}). Avbryter.")

    now = datetime.datetime.now()
    backup = f"backup-deaktiver-{now:%Y%m%d-%H%M%S}.json"
    json.dump({"laget": now.isoformat(timespec="seconds"), "dokumenter": [{"id": i, "active_for": docs[i].get("active", True)} for i in aktive]},
              open(backup, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Sikkerhetskopi:", backup)
    res = col.update_many(
        {"id": {"$in": aktive}},
        {"$set": {"active": False, "deactivated_at": now.isoformat(timespec="seconds"),
                  "deactivated_reason": a.grunn, "deactivated_by": "tools/deaktiver_fra_liste.py"}})
    print(f"Deaktivert {res.modified_count} av {len(aktive)}. Angre med: --gjenopprett {backup}")


if __name__ == "__main__":
    main()
