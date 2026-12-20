import json, re
from pathlib import Path
DEFAULT_FILE=Path(__file__).resolve().parent.parent/"test_data"/"knowledge_base.json"
def tokens(s): return re.findall(r"[a-z0-9]+",(s or "").lower())
class KnowledgeBase:
    def __init__(self,path=DEFAULT_FILE):
        self.docs=json.loads(Path(path).read_text(encoding="utf-8"))
    def retrieve(self,query,top_k=3):
        q=set(tokens(query)); scored=[]
        for doc in self.docs:
            words=set(tokens(doc["text"])); score=len(q & words)
            if score: scored.append((score,doc))
        scored.sort(key=lambda x:x[0],reverse=True)
        return [{"id":d["id"],"text":d["text"],"score":s} for s,d in scored[:top_k]]
    def context(self,query):
        return [d["text"] for d in self.retrieve(query)]
