"""Desktop GUI launcher for Duplicate Payment Detector."""

from finforensic_core.gui import launch
from finforensic_duplicate_payment_detector.duplicates import analyze

if __name__ == "__main__":
    launch("Duplicate Payment Detector", analyze, db_path="finforensic-duplicate-payment-detector-cases.db")
