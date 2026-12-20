from app.agent import ShopEasyAgent
if __name__=="__main__":
    agent=ShopEasyAgent()
    print("ShopEasy assistant. Type exit to quit.")
    while True:
        q=input("\\nYou: ").strip()
        if q.lower() in {"exit","quit"}: break
        r=agent.run(q)
        print("\\nShopEasy:",r.answer)
        if r.tool_calls: print("Tools:",[x["name"] for x in r.tool_calls])
        print(f"Mode: {r.model} | estimated tokens: {r.estimated_tokens}")
