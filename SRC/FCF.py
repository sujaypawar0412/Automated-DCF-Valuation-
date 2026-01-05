def calculate_fcff(ebit, tax, dep, capex, wc):
    nopat = ebit * (1 - tax)
    return nopat + dep - capex - wc
