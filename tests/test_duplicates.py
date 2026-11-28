from finforensic_duplicate_payment_detector.duplicates import analyze

def test_finds_duplicate():
    rows = [{"payee": "X", "amount": 50, "date": "2026-01-01"},
            {"payee": "X", "amount": 50, "date": "2026-01-01"}]
    assert len(analyze(rows)["candidates"]) == 1

def test_ignore_different_payee():
    rows = [{"payee": "X", "amount": 50, "date": "2026-01-01"},
            {"payee": "Y", "amount": 50, "date": "2026-01-01"}]
    assert analyze(rows)["candidates"] == []
