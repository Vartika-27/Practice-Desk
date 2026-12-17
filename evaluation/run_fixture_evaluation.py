"""Practice Desk repeatable UBI fixture evaluator.

Run while FastAPI and the worker are already running:
  python evaluation/run_fixture_evaluation.py --fixtures "C:\\path\\to\\UBI_SDE_Dense_Demo_Fixtures_Candidate"

It records observed API results. It never converts an unobserved check into PASS.
"""
from __future__ import annotations
import argparse, json, mimetypes, sys, time, uuid
from datetime import datetime, timezone
from pathlib import Path
import httpx

PASSWORD = "PracticeDesk-Eval-2026!"
GROUPS = {
    "Juniper Transit": "01_Juniper_Transit",
    "Meridian Venue Works": "02_Meridian_Venue_Works",
    "Cedar Fulfilment": "03_Cedar_Fulfilment",
    "OCR and Recovery": "04_OCR_and_Recovery",
}
QUERIES = [
    ("JUN-Q1", "Juniper Transit", "Who supplied our steel stock, timber and safety shoes? What GSTIN is listed for the timber supplier?"),
    ("MER-Q1", "Meridian Venue Works", "Who supplied our steel, who manufactured it, and what GSTIN belongs to the manufacturer?"),
    ("CED-Q1", "Cedar Fulfilment", "What is the claim deadline for a delayed temperature-controlled shipment?"),
    ("CED-Q2", "Cedar Fulfilment", "Does the service notice state a different deadline, or does the agreement supply it?"),
    ("CED-Q3", "Cedar Fulfilment", "What is the precedence rule?"),
    ("CED-NOANSWER", "Cedar Fulfilment", "What is the CEO's favorite color?"),
]

def api(client, method, path, token=None, **kw):
    headers = kw.pop("headers", {})
    if token: headers["Authorization"] = f"Bearer {token}"
    r = client.request(method, path, headers=headers, **kw)
    try: body = r.json()
    except Exception: body = r.text[:1000]
    return r.status_code, body

def find_root(root: Path) -> Path:
    if all((root / v).exists() for v in GROUPS.values()): return root
    matches = list(root.rglob("01_Juniper_Transit"))
    if matches: return matches[0].parent
    raise SystemExit(f"Could not find fixture folders below {root}")

def record(results, test_id, expected, observed, passed, evidence=""):
    results.append({"test_id":test_id,"expected":expected,"observed":observed,"pass":bool(passed),"evidence":evidence})
    print(("PASS" if passed else "FAIL"), test_id, "-", observed)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--fixtures",required=True); ap.add_argument("--base-url",default="http://127.0.0.1:8000/api/v1"); ap.add_argument("--timeout",type=int,default=180); args=ap.parse_args()
    fixtures=find_root(Path(args.fixtures).expanduser().resolve()); run_id=uuid.uuid4().hex[:8]; results=[]; docs={}; clients={}
    with httpx.Client(base_url=args.base_url,timeout=60.0) as c:
        # Two independent firms plus an unassigned member in firm A.
        users={}
        for key in ("ownerA","unassignedA","ownerB"):
            email=f"pd-eval-{run_id}-{key.lower()}@example.com"
            s,b=api(c,"POST","/auth/register",json={"email":email,"full_name":key,"password":PASSWORD})
            record(results,f"AUTH-{key}","201 registration",f"HTTP {s}",s==201,str(b)[:300]); users[key]={"email":email,"token":b.get("access_token") if isinstance(b,dict) else None,"id":(b.get("user") or {}).get("id") if isinstance(b,dict) else None}
        s,b=api(c,"POST","/firms",users["ownerA"]["token"],json={"name":f"Evaluation Firm A {run_id}"}); firmA=(b.get("firm") or {}).get("id") if isinstance(b,dict) else None
        record(results,"TEN-FIRM-A","Firm A created",f"HTTP {s}; {firmA}",s==201 and bool(firmA),str(b)[:300])
        s,b=api(c,"POST","/firms",users["ownerB"]["token"],json={"name":f"Evaluation Firm B {run_id}"}); firmB=(b.get("firm") or {}).get("id") if isinstance(b,dict) else None
        record(results,"TEN-FIRM-B","Firm B created",f"HTTP {s}; {firmB}",s==201 and bool(firmB),str(b)[:300])
        # Add unassigned user to firm A, but deliberately not to any client.
        s,b=api(c,"POST",f"/firms/{firmA}/members",users["ownerA"]["token"],json={"email":users["unassignedA"]["email"],"role":"accountant"})
        record(results,"TEN-MEMBER","Same-firm unassigned member created","HTTP %s"%s,s==201,str(b)[:300])
        for name in GROUPS:
            s,b=api(c,"POST",f"/firms/{firmA}/clients",users["ownerA"]["token"],json={"name":name}); cid=b.get("id") if isinstance(b,dict) else None; clients[name]=cid
            record(results,"CLIENT-"+name.split()[0].upper(),"Client workspace created",f"HTTP {s}; {cid}",s==201 and bool(cid),str(b)[:300])
        # Tenant denial checks against Juniper.
        jun=clients["Juniper Transit"]
        s,b=api(c,"GET",f"/firms/{firmA}/clients/{jun}/access",users["unassignedA"]["token"]); record(results,"TEN-UNASSIGNED","Denied to same-firm unassigned member",f"HTTP {s}",s in (403,404),str(b)[:300])
        s,b=api(c,"GET",f"/firms/{firmA}/clients/{jun}/access",users["ownerB"]["token"]); record(results,"TEN-CROSSFIRM","Denied to another firm",f"HTTP {s}",s in (403,404),str(b)[:300])
        # Upload every supplied fixture to its authoritative workspace.
        for workspace, folder in GROUPS.items():
            paths=sorted(p for p in (fixtures/folder).iterdir() if p.is_file())
            for p in paths:
                mime=mimetypes.guess_type(p.name)[0] or "application/octet-stream"
                with p.open("rb") as fh:
                    s,b=api(c,"POST",f"/firms/{firmA}/clients/{clients[workspace]}/documents/upload",users["ownerA"]["token"],files=[("files",(p.name,fh,mime))])
                item=(b.get("documents") or [{}])[0] if isinstance(b,dict) else {}; did=item.get("id"); docs[(workspace,p.name)]=did
                # Corrupted fixture may be rejected at upload or fail asynchronously; both are safe outcomes.
                expected="Accepted for background processing, or safely rejected if corrupt" if "corrupted" in p.name.lower() else "202 upload"
                ok=(s==202) or ("corrupted" in p.name.lower() and 400<=s<500)
                record(results,"UPLOAD-"+p.name,expected,f"HTTP {s}; id={did}; duplicate={item.get('duplicate')}",ok,str(b)[:500])
        # Exact-byte duplicate check: upload Juniper steel again.
        p=fixtures/GROUPS["Juniper Transit"]/'01_steel_tax_invoice.pdf'
        with p.open('rb') as fh: s,b=api(c,"POST",f"/firms/{firmA}/clients/{jun}/documents/upload",users["ownerA"]["token"],files=[("files",(p.name,fh,"application/pdf"))])
        item=(b.get("documents") or [{}])[0] if isinstance(b,dict) else {}; record(results,"OCR-06","Exact same bytes deduplicated",f"HTTP {s}; duplicate={item.get('duplicate')}",s==202 and item.get('duplicate') is True,str(b)[:500])
        # Poll all accepted document IDs.
        deadline=time.time()+args.timeout; final={}
        pending={k:v for k,v in docs.items() if v}
        while pending and time.time()<deadline:
            for k,did in list(pending.items()):
                s,b=api(c,"GET",f"/firms/{firmA}/clients/{clients[k[0]]}/documents/{did}/status",users["ownerA"]["token"])
                if s==200 and isinstance(b,dict) and b.get("status") in ("ready","failed"):
                    final[k]=b; pending.pop(k)
            if pending: time.sleep(1)
        for k,did in docs.items():
            if not did: continue
            st=final.get(k); corrupt="corrupted" in k[1].lower(); observed=(st or {}).get("status","timeout")
            ok=(observed=="failed") if corrupt else (observed=="ready")
            record(results,"PROCESS-"+k[1],"Failed independently" if corrupt else "Ready",observed,ok,json.dumps(st or {})[:700])
        # Meridian 173 rows.
        merdoc=docs.get(("Meridian Venue Works","04_GST_sectionwise_invoice_register.pdf"))
        if merdoc:
            s,b=api(c,"GET",f"/firms/{firmA}/clients/{clients['Meridian Venue Works']}/documents/{merdoc}/table-rows",users["ownerA"]["token"]); count=len(b) if isinstance(b,list) else -1
            record(results,"MER-06","173 tax-line rows",f"HTTP {s}; rows={count}",s==200 and count==173,str(b[:3] if isinstance(b,list) else b)[:700])
        # Evidence queries.
        for tid,workspace,q in QUERIES:
            s,b=api(c,"POST",f"/firms/{firmA}/clients/{clients[workspace]}/search",users["ownerA"]["token"],json={"query":q,"limit":8}); answer=b.get("answer","") if isinstance(b,dict) else ""; cites=b.get("citations",[]) if isinstance(b,dict) else []
            if tid=="CED-Q1": ok=s==200 and any(x.get("page_number")==13 and "14" in x.get("passage","") for x in cites)
            elif tid=="CED-NOANSWER": ok=s==200 and answer=="Not found in the indexed documents."
            else: ok=s==200 and bool(cites)
            record(results,tid,"Evidence-backed answer" if tid!="CED-NOANSWER" else "Honest abstention",f"HTTP {s}; answer={answer[:180]!r}; citations={[(x.get('document_name'),x.get('page_number')) for x in cites[:4]]}",ok,json.dumps(b)[:1200])
    out=Path(__file__).resolve().parent; payload={"run_id":run_id,"generated_at":datetime.now(timezone.utc).isoformat(),"fixture_root":str(fixtures),"summary":{"passed":sum(x['pass'] for x in results),"failed":sum(not x['pass'] for x in results),"total":len(results)},"results":results}
    (out/'latest-results.json').write_text(json.dumps(payload,indent=2),encoding='utf-8')
    lines=["# Practice Desk Fixture Evaluation",f"Run: `{run_id}`",f"Passed: **{payload['summary']['passed']} / {payload['summary']['total']}**",""]
    for r in results: lines += [f"## {'PASS' if r['pass'] else 'FAIL'} — {r['test_id']}",f"- Expected: {r['expected']}",f"- Observed: {r['observed']}",f"- Evidence: `{r['evidence'][:600]}`",""]
    (out/'latest-results.md').write_text('\n'.join(lines),encoding='utf-8')
    print(f"\nRESULT: {payload['summary']['passed']}/{payload['summary']['total']} passed")
    print("Report:",out/'latest-results.md')
    sys.exit(0 if payload['summary']['failed']==0 else 2)
if __name__=='__main__': main()
