def forecast_revenue(base_revenue, growth, years=5):
    return [base_revenue * (1 + growth) ** i for i in range(1, years+1)]
