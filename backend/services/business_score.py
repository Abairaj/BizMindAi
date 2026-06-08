def calculate_business_score(
    total_revenue,
    total_quantity
):

    score = 0

    if total_revenue > 100000:
        score += 50

    if total_quantity > 100:
        score += 50

    return score