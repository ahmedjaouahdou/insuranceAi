from database import save_complaint

test_data = {
    "text": "My insurance claim is delayed.",
    "severity": "High",
    "category": "Billing",
    "resolved": False
}

save_complaint(test_data)
print("Data saved! Refresh the DB Browser to see it.")