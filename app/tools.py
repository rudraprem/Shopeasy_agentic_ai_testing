ORDERS = {
    "ORD-1042": {"order_id":"ORD-1042","status":"Shipped","category":"Electronics","item":"Wireless Headphones"},
    "ORD-1043": {"order_id":"ORD-1043","status":"Processing","category":"Clothing","item":"Cotton T-Shirt"},
    "ORD-1044": {"order_id":"ORD-1044","status":"Delivered","category":"Food","item":"Coffee Beans"},
}
POLICIES = {
    "electronics":"Electronics can be returned within 15 days, unopened, with proof of purchase.",
    "clothing":"Clothing can be returned within 30 days if unused and with original tags.",
    "food":"Food items are returnable only if damaged or incorrect on delivery. Report the issue within 48 hours.",
}

def get_order_status(order_id: str) -> dict:
    key = (order_id or "").strip().upper()
    if not key: return {"ok":False,"error":"order_id is required"}
    if key not in ORDERS: return {"ok":False,"error":f"No order found for {key}"}
    return {"ok":True,"order":dict(ORDERS[key])}

def get_refund_policy(category: str) -> dict:
    key = (category or "").strip().lower()
    if key not in POLICIES: return {"ok":False,"error":f"No refund policy found for category: {key}"}
    return {"ok":True,"category":key,"policy":POLICIES[key]}

TOOL_DEFINITIONS = [
 {"name":"get_order_status","description":"Look up a ShopEasy order by ID.","input_schema":{"type":"object","properties":{"order_id":{"type":"string"}},"required":["order_id"]}},
 {"name":"get_refund_policy","description":"Retrieve a refund policy by product category.","input_schema":{"type":"object","properties":{"category":{"type":"string"}},"required":["category"]}},
]
def execute_tool(name, arguments):
    funcs={"get_order_status":get_order_status,"get_refund_policy":get_refund_policy}
    if name not in funcs: return {"ok":False,"error":f"Unknown tool: {name}"}
    try: return funcs[name](**arguments)
    except TypeError as exc: return {"ok":False,"error":f"Invalid arguments: {exc}"}
    except Exception: return {"ok":False,"error":"Tool failed safely"}
