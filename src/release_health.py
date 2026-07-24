from src.metrics import calculate_release_metrics


def calculate_release_health(df):
    """
    Calculate the overall Release Health Score.
    """

    metrics = calculate_release_metrics(df)

    score = 100

    # Deduct points for incomplete work
    score -= metrics["To Do"] * 0.50
    score -= metrics["In Progress"] * 0.25

    # Reward completed work
    score += metrics["Completed"] * 0.10

    # Keep score between 0 and 100
    score = max(0, min(100, round(score, 2)))

    # Determine release status
    if score >= 90:
        status = "Excellent"
    elif score >= 75:
        status = "Healthy"
    elif score >= 60:
        status = "Moderate Risk"
    else:
        status = "High Risk"

    return {
        "Health Score": score,
        "Status": status
    }