class TokenBucket:
    def __init__(self, capacity, rate, now):
        self.cap, self.rate, self.now = capacity, rate, now
        self.tokens, self.t = float(capacity), now()
    def allow(self, cost=1):
        t = self.now(); self.tokens = min(self.cap, self.tokens + (t - self.t) * self.rate); self.t = t
        if self.tokens >= cost:
            self.tokens -= cost; return True
        return False
