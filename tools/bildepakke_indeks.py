"""Read-only indeks for en bildepakke-mappe (Thai2Drive).

Rører ikke filene i mappen. Skriver bare to filer i <mappe>/_SYSTEM/:
  INDEKS.json   alle filer (sti, størrelse, dato, type, SHA-256 for bilder og pakker)
  OVERSIKT.md   lesbar oversikt per undermappe, duplikater og status

Status settes bare i <mappe>/_SYSTEM/STATUS.json (redigeres av et menneske).
Alt som ikke står der får UKJENT. Scriptet gjetter aldri APPROVED.

Bruk:
  python tools/bildepakke_indeks.py "<mappe>" [--no-hash]
"""
import argparse
import collections
import datetime
import hashlib
import json
import os
import sys

IMG = {".png", ".jpg", ".jpeg", ".webp"}
HASH_EXT = IMG | {".zip", ".pdf", ".xlsx"}
STATUSER = [
    "APPROVED", "NEEDS_QA", "MISSING", "MUST_DOWNLOAD", "REPLACED_REFERENCE",
    "SAFE_FOR_TERMINAL_IMPORT", "HOLD_FOR_REVIEW", "BLOCKED", "HISTORISK", "UKJENT",
]


def long(p):
    """Windows MAX_PATH-trygg sti."""
    p = os.path.abspath(p)
    if os.name == "nt" and not p.startswith("\\\\?\\"):
        return "\\\\?\\" + p
    return p


def sha256(path):
    h = hashlib.sha256()
    with open(long(path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mappe")
    ap.add_argument("--no-hash", action="store_true")
    a = ap.parse_args()

    root = os.path.abspath(a.mappe)
    sysdir = os.path.join(root, "_SYSTEM")
    os.makedirs(long(sysdir), exist_ok=True)

    status_path = os.path.join(sysdir, "STATUS.json")
    status = {}
    if os.path.exists(long(status_path)):
        status = json.load(open(long(status_path), encoding="utf-8"))

    files, errors = [], []
    for d, dirs, fs in os.walk(long(root)):
        dirs[:] = [x for x in dirs if x != "_SYSTEM"]
        for f in fs:
            fp = os.path.join(d, f)
            rel = os.path.relpath(fp, long(root)).replace("\\", "/")
            ext = os.path.splitext(f)[1].lower()
            try:
                st = os.stat(fp)
                rec = {
                    "sti": rel,
                    "type": "bilde" if ext in IMG else (ext or "ingen"),
                    "bytes": st.st_size,
                    "endret": datetime.date.fromtimestamp(st.st_mtime).isoformat(),
                }
                if not a.no_hash and ext in HASH_EXT:
                    rec["sha256"] = sha256(fp)
                files.append(rec)
            except OSError as e:
                errors.append({"sti": rel, "feil": str(e)})

    files.sort(key=lambda r: r["sti"])

    groups = collections.OrderedDict()
    for r in files:
        top = r["sti"].split("/")[0] if "/" in r["sti"] else "(rotnivå)"
        g = groups.setdefault(top, {"filer": 0, "bilder": 0, "bytes": 0, "typer": collections.Counter(), "nyeste": ""})
        g["filer"] += 1
        g["bilder"] += r["type"] == "bilde"
        g["bytes"] += r["bytes"]
        g["typer"][r["type"]] += 1
        g["nyeste"] = max(g["nyeste"], r["endret"])

    by_hash = collections.defaultdict(list)
    for r in files:
        if r.get("sha256") and r["type"] == "bilde":
            by_hash[r["sha256"]].append(r["sti"])
    dup = {h: p for h, p in by_hash.items() if len(p) > 1}

    ukjente = [k for k in groups if status.get(k, "UKJENT") not in STATUSER]
    for k in groups:
        status.setdefault(k, "UKJENT")
    json.dump(status, open(long(status_path), "w", encoding="utf-8"), ensure_ascii=False, indent=2, sort_keys=True)

    json.dump(
        {
            "laget": datetime.datetime.now().isoformat(timespec="seconds"),
            "mappe": root,
            "antall_filer": len(files),
            "feil": errors,
            "filer": files,
        },
        open(long(os.path.join(sysdir, "INDEKS.json")), "w", encoding="utf-8"),
        ensure_ascii=False, indent=1,
    )

    md = ["# Oversikt over bildepakke-mappen", "",
          f"Laget {datetime.date.today().isoformat()} av `tools/bildepakke_indeks.py` (kun lesing).",
          "Status settes i `STATUS.json` av et menneske. Scriptet gjetter aldri APPROVED; alt uten status er UKJENT.", "",
          f"Totalt: {len(files)} filer, {sum(g['bilder'] for g in groups.values())} bilder, "
          f"{sum(g['bytes'] for g in groups.values()) // 1048576} MB. Filer som ikke kunne leses: {len(errors)}.", "",
          "| Gruppe | Filer | Bilder | MB | Nyeste | Status |", "|---|---|---|---|---|---|"]
    for k, g in groups.items():
        md.append(f"| {k} | {g['filer']} | {g['bilder']} | {g['bytes'] // 1048576} | {g['nyeste']} | {status.get(k, 'UKJENT')} |")
    md += ["", f"## Duplikater (samme SHA-256): {len(dup)} grupper", ""]
    for h, ps in list(dup.items())[:50]:
        md.append(f"- `{h[:12]}…`: " + "; ".join(f"`{p}`" for p in ps))
    if len(dup) > 50:
        md.append(f"- … og {len(dup) - 50} flere i INDEKS.json")
    md += ["", "## Tillatte statuser", "", ", ".join(f"`{s}`" for s in STATUSER), ""]
    if errors:
        md += ["## Filer som ikke kunne leses", ""] + [f"- `{e['sti']}`: {e['feil']}" for e in errors[:30]] + [""]
    open(long(os.path.join(sysdir, "OVERSIKT.md")), "w", encoding="utf-8").write("\n".join(md))

    print(f"Indeksert {len(files)} filer, {len(groups)} grupper, {len(dup)} duplikatgrupper, {len(errors)} feil.")
    print(f"Skrev til {sysdir}")


if __name__ == "__main__":
    sys.exit(main())
