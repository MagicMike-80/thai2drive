"""Validerer og lager endelig pakke. Bruk: python3 validate.py [--build]
Leser pulje_*.json, sjekker format, deduper, blander svarplassering jevnt A-D (seedet),
skriver sporsmal_500_ferdig.json med active=false."""
import json, glob, random, sys, re, collections
L = "ABCD"; CATS = {"Traffic Signs","Traffic Rules","Right of Way","Safety","Parking","Road Conditions"}
errs=[]; qs=[]
for f in sorted(glob.glob(__file__.rsplit("/",1)[0]+"/pulje_*.json")):
    for q in json.load(open(f, encoding="utf-8")):
        e=[]
        def need(c,m):
            if not c: e.append(m)
        need(re.fullmatch(r"VQ-\d\d-\d\d",q.get("id","")),"id")
        need(q.get("category") in CATS,"category")
        for k in ("question","explanation"):
            for l in ("no","en","th"): need(isinstance(q.get(k,{}).get(l),str) and len(q[k][l])>5,f"{k}.{l}")
        o=q.get("options",[]); need(len(o)==4 and [x.get("id") for x in o]==list(L),"options ids")
        for x in o:
            for l in ("no","en","th"): need(isinstance(x.get("text",{}).get(l),str) and x["text"][l].strip(),f"opt {x.get('id')}.{l}")
        need(q.get("correctOptionId")=="A","correct må være A i kildefil")
        need(q.get("kilde"),"kilde")
        txt=[x["text"]["no"].strip().lower() for x in o]; need(len(set(txt))==4,"duplikate alternativer")
        need(not any(re.search(r"alle (over|ovenfor)|ingen av|^a og b",t) for t in txt),"forbudt alternativformulering")
        if e: errs.append((q.get("id"),f.split("/")[-1],e))
        qs.append(q)
ids=collections.Counter(q.get("id") for q in qs); errs+= [(i,"dup id",[]) for i,c in ids.items() if c>1]
nq=collections.Counter(q["question"]["no"].strip().lower() for q in qs if "question" in q); errs+=[(t[:50],"dup spørsmål",[]) for t,c in nq.items() if c>1]
print("spørsmål:",len(qs),"feil:",len(errs))
for x in errs[:40]: print(x)
if "--build" in sys.argv and not errs:
    rnd=random.Random(20261205)
    targets=[L[i%4] for i in range(len(qs))]; rnd.shuffle(targets)
    out=[]
    for q,t in zip(qs,targets):
        o=q["options"]; correct=o[0]; others=o[1:]; rnd.shuffle(others)
        new=others[:]; new.insert(L.index(t),correct)
        q=dict(q); q["options"]=[{"id":L[i],"text":x["text"]} for i,x in enumerate(new)]; q["correctOptionId"]=t
        q["active"]=False; q["review_status"]="UTKAST_VENTER_MICHAEL"; q["batch"]="vanskelig_500_2026-12-05"
        out.append(q)
    json.dump(out,open(__file__.rsplit("/",1)[0]+"/sporsmal_500_ferdig.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print("svarfordeling:",dict(collections.Counter(q["correctOptionId"] for q in out)))
