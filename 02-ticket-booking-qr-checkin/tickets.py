"""Ticket booking with unique ticket codes and door check-in.

Each booking issues a short human-readable code (also suitable for
encoding in a QR code by a front end). Check-in succeeds exactly once.
"""
from __future__ import annotations
import hashlib, secrets
from dataclasses import dataclass, field

@dataclass
class Ticket:
    code: str; event: str; holder: str; tier: str; price: float
    checked_in: bool = False

class BoxOffice:
    def __init__(self, event, capacity, tiers):
        """tiers: dict tier name -> price, e.g. {"General": 20, "VIP": 50}"""
        self.event, self.capacity, self.tiers = event, capacity, dict(tiers)
        self.tickets: dict[str, Ticket] = {}

    @property
    def remaining(self): return self.capacity - len(self.tickets)

    def book(self, holder, tier="General", quantity=1):
        if tier not in self.tiers: raise ValueError(f"unknown tier {tier}")
        if quantity > self.remaining: raise ValueError("not enough capacity")
        issued = []
        for _ in range(quantity):
            code = self._new_code(holder)
            t = Ticket(code, self.event, holder, tier, self.tiers[tier])
            self.tickets[code] = t; issued.append(t)
        return issued

    def _new_code(self, holder):
        while True:
            raw = f"{self.event}|{holder}|{secrets.token_hex(8)}"
            code = "TKT-" + hashlib.sha256(raw.encode()).hexdigest()[:8].upper()
            if code not in self.tickets: return code

    def check_in(self, code):
        t = self.tickets.get(code.strip().upper())
        if t is None: return {"ok": False, "reason": "ticket not found"}
        if t.checked_in: return {"ok": False, "reason": "already checked in", "holder": t.holder}
        t.checked_in = True
        return {"ok": True, "holder": t.holder, "tier": t.tier}

    def summary(self):
        return {"event": self.event, "capacity": self.capacity,
                "sold": len(self.tickets), "remaining": self.remaining,
                "checked_in": sum(t.checked_in for t in self.tickets.values()),
                "revenue": sum(t.price for t in self.tickets.values())}

def demo():
    box = BoxOffice("Community Concert", capacity=100,
                    tiers={"General": 20, "VIP": 50, "Early Bird": 15})
    mine = box.book("Ada Example", "VIP", 2)
    for t in mine: print(t.code, t.tier, t.price)
    print(box.check_in(mine[0].code))
    print(box.check_in(mine[0].code))   # second scan is rejected
    print(box.summary())

if __name__ == "__main__": demo()
