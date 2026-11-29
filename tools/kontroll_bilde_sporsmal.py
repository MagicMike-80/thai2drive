"""Read-only kontroll av koblingen bilde <-> spørsmål for K- og L-pakkene.

Endrer ingen pakkefiler og skriver ingenting til databasen. Skriver bare til
<ut>/KONTROLL/: RAPPORT.md, RAPPORT.csv og SJEKK.html (bilde + spørsmål side om side til Michaels stikkprøve).
Dette er IKKE en godkjenning. Michael godkjenner bilde og spørsmål sammen.

Bruk:
  python tools/kontroll_bilde_sporsmal.py "<output/quizbilder-fagkontroll-20261121>"
"""
import collections
import csv
import hashlib
import html
import json
import os
import sys

PAKKER = [
    ("K-orig 1-100", "pakke-komplett-20261123/sporsmal-json/kombinasjon-001-100-originaler-import-utkast.json"),
    ("K-varianter", "pakke-komplett-20261123/sporsmal-json/kombinasjon-varianter-import-utkast.json"),
    ("L-orig 101-200", "pakke-komplett-20261123/sporsmal-json/kombinasjon-101-200-originaler-import-utkast.json"),
    ("L-varianter 101-200", "pakke-komplett-20261123/sporsmal-json/kombinasjon-101-200-varianter-import-utkast.json"),
]
BILDEMAPPER = [
    "THAI2DRIVE_IMAGES_FOR_ANTI_20261123/APPROVED/thai2drive-sporsmal-1-100-2026-11-23/images",
    "gpt-101-200-v2/thai2drive-sporsmal-101-200-2026-11-23/images",
]
SHA_CSV = "THAI2DRIVE_IMAGES_FOR_ANTI_20261123/APPROVED/thai2drive-sporsmal-1-100-2026-11-23/image-map-sha256.csv"
THAI = range(0x0E00, 0x0E80)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def har_thai(s):
    return any(ord(c) in THAI for c in s)


def main():
    root = os.path.abspath(sys.argv[1])
    ut = os.path.join(root, "KONTROLL")
    os.makedirs(ut, exist_ok=True)

    filer = {}
    for m in BILDEMAPPER:
        d = os.path.join(root, m)
        if os.path.isdir(d):
            for f in os.listdir(d):
                filer.setdefault(f, os.path.join(d, f))

    csv_sha = {}
    p = os.path.join(root, SHA_CSV)
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            csv_sha[r["filename"]] = r["sha256"]

    sha_cache = {}
    rader, alle = [], {}
    for navn, rel in PAKKER:
        for q in json.load(open(os.path.join(root, rel), encoding="utf-8")):
            alle[q["utkast_id"]] = q
            funn = []
            ref = q.get("image_ref", "")
            path = filer.get(ref)
            if not ref:
                funn.append("MANGLER image_ref")
            elif not path:
                funn.append("BILDEFIL IKKE FUNNET")
            else:
                if path not in sha_cache:
                    sha_cache[path] = sha(path)
                if ref in csv_sha and csv_sha[ref] != sha_cache[path]:
                    funn.append("SHA STEMMER IKKE med image-map")
                if ref not in csv_sha:
                    funn.append("ingen SHA i image-map (101-200 eller ukjent)")
            for sprak in ("no", "th", "en"):
                alt = q.get(f"alternativer_{sprak}") or {}
                if sorted(alt) != ["A", "B", "C", "D"] or any(not str(v).strip() for v in alt.values()):
                    funn.append(f"alternativer_{sprak} ikke fire komplette")
            if q.get("fasit") not in ("A", "B", "C", "D"):
                funn.append("ugyldig fasit")
            for f in ("sporsmal_no", "sporsmal_th", "sporsmal_en"):
                if not str(q.get(f, "")).strip():
                    funn.append(f"{f} tom")
            txt_th = (q.get("sporsmal_th", "") + " ".join((q.get("alternativer_th") or {}).values()))
            if txt_th and not har_thai(txt_th):
                funn.append("thai-tekst har ikke thai-tegn")
            va = q.get("variant_av")
            if va and va not in alle and not any(va == k for k in alle):
                pass  # sjekkes etter at alle er lest
            rader.append({"pakke": navn, "id": q["utkast_id"], "bilde": ref, "fasit": q.get("fasit"),
                          "variant_av": va or "", "funn": "; ".join(funn) or "OK"})

    for r in rader:
        if r["variant_av"] and r["variant_av"] not in alle:
            r["funn"] = (r["funn"] + "; " if r["funn"] != "OK" else "") + "variant_av peker på ukjent id"

    # kryss-sjekker
    bilde_bruk = collections.defaultdict(list)
    for r in rader:
        bilde_bruk[r["bilde"]].append(r["id"])
    delt = {b: ids for b, ids in bilde_bruk.items() if b and len(ids) > 1}
    fasit_fordeling = collections.defaultdict(collections.Counter)
    for r in rader:
        fasit_fordeling[r["pakke"]][r["fasit"]] += 1

    with open(os.path.join(ut, "RAPPORT.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rader[0]))
        w.writeheader()
        w.writerows(rader)

    n_ok = sum(1 for r in rader if r["funn"] == "OK")
    md = ["# Kontroll: bilde <-> spørsmål (kun lesing)", "",
          "IKKE en godkjenning. Michael godkjenner bilde og spørsmål sammen. Ingenting er importert.", "",
          f"Totalt {len(rader)} spørsmål, {n_ok} uten funn, {len(rader) - n_ok} med funn.", "",
          "| Pakke | Spørsmål | Uten funn | Fasit A/B/C/D |", "|---|---|---|---|"]
    for navn, _ in PAKKER:
        rs = [r for r in rader if r["pakke"] == navn]
        fd = fasit_fordeling[navn]
        md.append(f"| {navn} | {len(rs)} | {sum(1 for r in rs if r['funn'] == 'OK')} | "
                  f"{fd['A']}/{fd['B']}/{fd['C']}/{fd['D']} |")
    md += ["", f"Bilder brukt av mer enn ett spørsmål: {len(delt)}", ""]
    typer = collections.Counter()
    for r in rader:
        for t in r["funn"].split("; "):
            if t != "OK":
                typer[t] += 1
    md.append("## Funn per type")
    md += [f"- {t}: {n}" for t, n in typer.most_common()] or ["- ingen"]
    md += ["", "## Første 40 med funn (resten i RAPPORT.csv)", ""]
    md += [f"- `{r['id']}` ({r['pakke']}): {r['funn']}" for r in rader if r["funn"] != "OK"][:40]
    open(os.path.join(ut, "RAPPORT.md"), "w", encoding="utf-8").write("\n".join(md))

    # Michaels sjekkside: bilde + spørsmål
    kort = []
    for r in rader:
        q = alle[r["id"]]
        path = filer.get(r["bilde"])
        src = ("file:///" + path.replace("\\", "/")) if path else ""
        alt = "".join(
            f"<li{' class=fasit' if k == q['fasit'] else ''}><b>{k}</b> {html.escape(q['alternativer_no'][k])}"
            f"<br><span>{html.escape(q['alternativer_th'][k])}</span></li>" for k in "ABCD" if k in q["alternativer_no"])
        kort.append(
            f"<section class='{'bad' if r['funn'] != 'OK' else ''}'><div class=bi>"
            f"{'<img loading=lazy src=' + chr(34) + src + chr(34) + '>' if src else '<i>ingen bildefil</i>'}</div>"
            f"<div><h3>{html.escape(r['id'])} <small>{html.escape(r['pakke'])}</small></h3>"
            f"<p><b>{html.escape(q['sporsmal_no'])}</b></p><p>{html.escape(q['sporsmal_th'])}</p>"
            f"<p class=en>{html.escape(q['sporsmal_en'])}</p><ol type=A>{alt}</ol>"
            f"<p>Fasit: <b>{q['fasit']}</b> &nbsp; {html.escape(r['funn'])}</p></div></section>")
    css = ("body{font-family:Segoe UI,Arial;margin:16px;background:#f5f6f8}section{display:flex;gap:16px;background:#fff;"
           "border:1px solid #ccd;margin:10px 0;padding:10px;border-radius:6px}section.bad{border-color:#d33}"
           ".bi{flex:0 0 420px}.bi img{width:420px;border-radius:4px}h3{margin:0}small{color:#667}.en{color:#556}"
           "ol{padding-left:22px}li.fasit{background:#e4f6e4}li span{color:#445}")
    open(os.path.join(ut, "SJEKK.html"), "w", encoding="utf-8").write(
        f"<!doctype html><meta charset=utf-8><title>Sjekk bilde og spørsmål</title><style>{css}</style>"
        f"<h2>Sjekk bilde og spørsmål ({len(rader)})</h2><p>Kun visning. Ikke godkjenning.</p>" + "".join(kort))

    print(f"{len(rader)} spørsmål, {n_ok} uten funn, {len(delt)} delte bilder")
    for t, n in typer.most_common():
        print(f"  {n:4d}  {t}")
    print("Skrev til", ut)


if __name__ == "__main__":
    main()
