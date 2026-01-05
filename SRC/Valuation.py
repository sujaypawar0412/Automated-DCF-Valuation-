def discount_cash_flows(fcfs, wacc):
    
    discounted = []

    for i, fcf in enumerate(fcfs):
        pv = fcf / ((1 + wacc) ** (i + 1))
        discounted.append(pv)

    return discounted


def terminal_value(last_fcf, wacc, g):
    """
    Calculates terminal value using Gordon Growth Model

    Parameters:
    last_fcf (float): Final year FCFF
    wacc (float): Discount rate
    g (float): Terminal growth rate

    Returns:
    float: Terminal Value
    """
    return (last_fcf * (1 + g)) / (wacc - g)


def enterprise_value(discounted_fcfs, discounted_tv):
    """
    Calculates Enterprise Value

    Parameters:
    discounted_fcfs (list): Present value of FCFFs
    discounted_tv (float): Present value of terminal value

    Returns:
    float: Enterprise Value
    """
    return sum(discounted_fcfs) + discounted_tv


def equity_value(enterprise_value, net_debt):
    """
    Calculates Equity Value

    Parameters:
    enterprise_value (float)
    net_debt (float)

    Returns:
    float: Equity Value
    """
    return enterprise_value - net_debt


def value_per_share(equity_value, shares_outstanding):
    """
    Calculates intrinsic value per share

    Parameters:
    equity_value (float)
    shares_outstanding (int)

    Returns:
    float: Value per Share
    """
    return equity_value / shares_outstanding
