import re, json
from .schemas import ModelTurn, ToolCall
from .tools import TOOL_DEFINITIONS

class MockModel:
    model_name="mock-shopeasy-v1"
    def respond(self,messages,system):
        content=messages[-1]["content"]
        if isinstance(content,list):
            for block in content:
                if block.get("type")=="tool_result":
                    data=json.loads(block["content"])
                    if "order" in data:
                        o=data["order"]
                        return ModelTurn(text=f"Order {o['order_id']} is currently {o['status']}. The item is {o['item']}.")
                    if "policy" in data: return ModelTurn(text=data["policy"])
                    if "error" in data: return ModelTurn(text=data["error"])
        text=str(content); low=text.lower()
        m=re.search(r"ORD-\d+",text,re.I)
        if m and any(w in low for w in ["order","status","track","where"]):
            return ModelTurn(tool_calls=[ToolCall("get_order_status",{"order_id":m.group().upper()})])
        cat=next((c for c in ["electronics","clothing","food"] if c in low),None)
        if cat and any(w in low for w in ["refund","return","policy"]):
            return ModelTurn(tool_calls=[ToolCall("get_refund_policy",{"category":cat})])
        if any(w in low for w in ["refund","return","policy"]):
            return ModelTurn(text="Please tell me the product category (electronics, clothing, or food).")
        return ModelTurn(text="I can help with ShopEasy order status, refund policies, and customer support questions.")

class AnthropicModel:
    model_name="anthropic"
    def __init__(self,api_key,model):
        if not api_key: raise ValueError("ANTHROPIC_API_KEY is required for live mode")
        import anthropic
        self.client=anthropic.Anthropic(api_key=api_key); self.model=model
    def respond(self,messages,system):
        response=self.client.messages.create(model=self.model,max_tokens=700,system=system,tools=TOOL_DEFINITIONS,messages=messages)
        text=[]; calls=[]
        for block in response.content:
            if block.type=="text": text.append(block.text)
            elif block.type=="tool_use": calls.append(ToolCall(block.name,dict(block.input),block.id))
        usage=response.usage
        return ModelTurn("\\n".join(text),calls,getattr(usage,"input_tokens",None),getattr(usage,"output_tokens",None))
