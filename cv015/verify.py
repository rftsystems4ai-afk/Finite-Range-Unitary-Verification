"""Run all integrated modules; missing files are failures, never skips."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parents[1]
def run():
    results=[]
    for n in range(1,15):
        path=ROOT/f"cv{n:03d}"/"verify.py"
        record={"module":f"CV-{n:03d}","path":str(path.relative_to(ROOT))}
        if not path.is_file():
            record.update(status="missing",returncode=None)
        else:
            record["sha256"]=hashlib.sha256(path.read_bytes()).hexdigest()
            try:
                p=subprocess.run([sys.executable,str(path)],cwd=ROOT,capture_output=True,text=True,timeout=300)
                record.update(status="pass" if p.returncode==0 else "fail",returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
            except subprocess.TimeoutExpired:
                record.update(status="timeout",returncode=None)
        results.append(record)
    receipt={"timestamp":datetime.now(timezone.utc).isoformat(),"python":sys.version,"results":results,"scope":"Process exit checks, not independent proof verification"}
    data=json.dumps(receipt,indent=2,sort_keys=True).encode()
    out=ROOT/"verification-receipt.json"
    out.write_bytes(data)
    print(data.decode())
    print("Receipt SHA256:",hashlib.sha256(data).hexdigest())
    return 0 if all(r["status"]=="pass" for r in results) else 1

if __name__=="__main__":
    sys.exit(run())
