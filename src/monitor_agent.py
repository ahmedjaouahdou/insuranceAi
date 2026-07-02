from collections import Counter

from database.database import get_all
from supervisor_agent import generate_supervisor_email


# -----------------------------
# Analyze all complaints
# -----------------------------
def analyze_daily_complaints():
    data = get_all()

    # No data case
    if not data:
        return {
            "alarm": False,
            "summary": "No complaints today.",
            "details": {}
        }

    # Extract fields
    severities = [c["severity"] for c in data]
    categories = [c["category"] for c in data]

    severity_count = Counter(severities)
    category_count = Counter(categories)

    summary_text = f"""
Total complaints: {len(data)}

Severity distribution:
- LOW: {severity_count.get("LOW", 0)}
- MEDIUM: {severity_count.get("MEDIUM", 0)}
- HIGH: {severity_count.get("HIGH", 0)}

Top categories:
{category_count.most_common(3)}
"""

    # Simple rule-based alert logic
    alarm = (
        severity_count.get("HIGH", 0) >= 3
        or len(data) >= 10
    )

    return {
        "alarm": alarm,
        "summary": summary_text,
        "details": {
            "severity_count": dict(severity_count),
            "category_count": dict(category_count)
        }
    }


# -----------------------------
# Main monitoring function
# -----------------------------
def run_monitoring():
    report = analyze_daily_complaints()

    print("\n=== DAILY REPORT ===")
    print(report["summary"])

    if report["alarm"]:
        print("\nALERT TRIGGERED - Sending to supervisor...\n")

        email = generate_supervisor_email(report["summary"])

        return {
            "status": "ALARM",
            "email": email,
            "report": report
        }

    return {
        "status": "OK",
        "report": report
    }