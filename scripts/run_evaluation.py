import json
from datetime import datetime,timezone
from pathlib import Path
from app.agent import ShopEasyAgent
ROOT=Path(__file__).resolve().parents[1]
def main():
    cases=json.loads((ROOT/"test_data"/"golden_cases.json").read_text(encoding="utf-8"))
    agent=ShopEasyAgent(); rows=[]
    for c in cases:
        result=agent.run(c["query"])
        checks={x:x.lower() in result.answer.lower() for x in c["must_contain"]}
        rows.append({"id":c["id"],"query":c["query"],"answer":result.answer,"checks":checks,"passed":all(checks.values())})
    report={"created_at":datetime.now(timezone.utc).isoformat(),"mode":agent.model.model_name,"passed":sum(x["passed"] for x in rows),"total":len(rows),"results":rows}
    out=ROOT/"reports"/"evaluation_report.json"; out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(f"Evaluation: {report['passed']}/{report['total']} passed. Report: {out}")
if __name__=="__main__": main()
