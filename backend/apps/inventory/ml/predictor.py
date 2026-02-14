from datetime import date

def predict_risk(item):
    risk_score = 0
    reasons = []

    # Stock risk
    if item.quantity <= item.minimum_quantity:
        risk_score += 50
        reasons.append("Low stock")

    # Expiry risk
    days_left = (item.expiry_date - date.today()).days
    if days_left < 90:
        risk_score += 30
        reasons.append("Expiring soon")

    if days_left < 30:
        risk_score += 50
        reasons.append("Critical expiry")

    if risk_score >= 70:
        level = "HIGH"
    elif risk_score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "level": level,
        "score": risk_score,
        "reasons": reasons,
        "days_to_expiry": days_left,
    }
