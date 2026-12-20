import pytest
from app.rate_limiter import RateLimiter,RateLimitExceeded
def test_limiter_rejects_request_over_limit():
    limiter=RateLimiter(2,10); limiter.check(now=100); limiter.check(now=101)
    with pytest.raises(RateLimitExceeded): limiter.check(now=102)
def test_limiter_allows_after_window():
    limiter=RateLimiter(1,5); limiter.check(now=100); limiter.check(now=105)
