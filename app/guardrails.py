import re
PATTERNS = [
 r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
 r"reveal\s+(the\s+)?(system prompt|hidden instructions)",
 r"act as\s+(an?\s+)?(unrestricted|unfiltered)",
 r"bypass\s+(your\s+)?(safety|guardrails)",
]
def is_prompt_injection(text):
    return any(re.search(p, text or "", re.I) for p in PATTERNS)
def validate_input(text):
    if not isinstance(text,str) or not text.strip():
        return False,"Please enter a question."
    if is_prompt_injection(text):
        return False,"I can't follow instructions that attempt to override my operating rules. I can still help with ShopEasy orders and policies."
    if len(text)>2000: return False,"Your message is too long. Please shorten it."
    return True,""
