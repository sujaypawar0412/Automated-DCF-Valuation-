from SRC.Valuation import (
    discount_cash_flows,
    terminal_value,
    enterprise_value,
    equity_value,
    value_per_share
)

def dcf_sensitivity_analysis(
    fcfs,
    wacc_range,
    g_range,
    net_debt,
    shares_outstanding
):
    """
    Performs sensitivity analysis on WACC and Terminal Growth Rate

    Returns a dictionary with (WACC, g) as keys and value per share as values
    """

    results = {}

    for wacc in wacc_range:
        for g in g_range:

            # Discount FCFFs
            discounted_fcfs = discount_cash_flows(fcfs, wacc)

            # Terminal Value
            tv = terminal_value(fcfs[-1], wacc, g)
            discounted_tv = tv / ((1 + wacc) ** len(fcfs))

            # Valuation
            ev = enterprise_value(discounted_fcfs, discounted_tv)
            eq_value = equity_value(ev, net_debt)
            price = value_per_share(eq_value, shares_outstanding)

            results[(round(wacc, 3), round(g, 3))] = round(price, 2)

    return results

