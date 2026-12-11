"""Offline fixture benchmark; lexical checks are screening, not correctness."""
import argparse, datetime, json, pathlib, time, urllib.request, hashlib
ROOT = pathlib.Path(__file__).parent
def score(task, answer):
    return {c: c.lower() in answer.lower() for c in task["checks"]}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--provider", choices=["ollama","import"], default="ollama")
    p.add_argument("--answers", type=pathlib.Path)
    p.add_argument("--out", type=pathlib.Path, required=True)
    p.add_argument("--task")
    a=p.parse_args()
    raw=(ROOT/"tasks.json").read_bytes()
    tasks=json.loads(raw)
    if a.task:
        tasks=[t for t in tasks if t["id"]==a.task]
        if not tasks: p.error("unknown task")
    imported=json.loads(a.answers.read_text()) if a.answers else {}
    if a.provider=="import" and not a.answers: p.error("--answers required")
    results=[]
    for t in tasks:
        start=time.monotonic()
        row={"id":t["id"]}
        try:
            if a.provider=="ollama":
                if a.model.endswith(":cloud"): raise ValueError("cloud model forbidden")
                payload={"model":a.model,"prompt":t["prompt"],"stream":False,"think":False,"options":{"temperature":0,"seed":42,"num_predict":1536,"num_ctx":4096}}
                req=urllib.request.Request("http://127.0.0.1:11434/api/generate",json.dumps(payload).encode(),{"Content-Type":"application/json"})
                with urllib.request.urlopen(req,timeout=180) as r: data=json.load(r)
                answer=data["response"]
                row.update({k:data.get(k) for k in ("eval_count","prompt_eval_count","total_duration","load_duration","done_reason")})
                row["seconds"]=round(time.monotonic()-start,3)
            else:
                answer=imported[t["id"]]["answer"]
                row["seconds"]=imported[t["id"]].get("seconds")
            row.update(answer=answer,checks=score(t,answer),status="completed")
        except Exception as e:
            row.update(status="error",error=str(e),seconds=round(time.monotonic()-start,3))
        results.append(row)
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps({"model":a.model,"provider":a.provider,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"fixture_sha256":hashlib.sha256(raw).hexdigest(),"results":results},indent=2)+"\n")
        print(t["id"],row["status"],row.get("seconds"),flush=True)
if __name__=="__main__": main()
