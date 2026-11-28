"""Find likely duplicate payment records."""

from __future__ import annotations

from itertools import combinations

def analyze(rows, threshold=7):
    candidates = []
    for i, j in combinations(range(len(rows)), 2):
        a, b = rows[i], rows[j]
        pa = str(a.get("payee", a.get("to", ""))).lower()
        pb = str(b.get("payee", b.get("to", ""))).lower()
        if not pa or pa != pb:
            continue
        amount_a = abs(float(a.get("amount", 0)))
        amount_b = abs(float(b.get("amount", 0)))
        if abs(amount_a - amount_b) > 0.01:
            continue
        day_a = str(a.get("date", ""))[:10]
        day_b = str(b.get("date", ""))[:10]
        if day_a == day_b:
            candidates.append({"pair": [i, j], "payee": pa, "amount": amount_a})
    return {"summary": f"{len(candidates)} duplicate candidates", "candidates": candidates}
