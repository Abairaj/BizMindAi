def generate_report(
    total_revenue,
    total_quantity,
    top_product,
    highest_region,
    business_score,
    predictions
):

    report = f"""
BUSINESS INTELLIGENCE REPORT

=================================

TOTAL REVENUE
₹{total_revenue:,.0f}

TOTAL UNITS SOLD
{total_quantity:,}

TOP PRODUCT
{top_product}

BEST REGION
{highest_region}

BUSINESS HEALTH SCORE
{business_score}/100

SALES FORECAST

Month 1 : ₹{predictions[0]:,.0f}
Month 2 : ₹{predictions[1]:,.0f}
Month 3 : ₹{predictions[2]:,.0f}

RECOMMENDATIONS

1. Focus on high-performing products.
2. Expand operations in top-performing regions.
3. Prepare inventory according to forecast.
4. Monitor declining sales trends.

=================================
"""

    return report