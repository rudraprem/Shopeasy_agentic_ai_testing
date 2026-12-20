import time
from collections import deque
from threading import Lock
class RateLimitExceeded(Exception): pass
class RateLimiter:
    def __init__(self,max_requests,window_seconds):
        if max_requests<1 or window_seconds<=0: raise ValueError("Invalid rate-limit configuration")
        self.limit=max_requests; self.window=window_seconds; self.events=deque(); self.lock=Lock()
    def check(self,now=None):
        current=time.monotonic() if now is None else now
        with self.lock:
            while self.events and current-self.events[0]>=self.window: self.events.popleft()
            if len(self.events)>=self.limit: raise RateLimitExceeded("Request limit exceeded")
            self.events.append(current)
