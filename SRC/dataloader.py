import pandas as pd

def load_financials():
    return pd.read_csv("Data/Financials.csv")


def load_assumptions():
    return pd.read_csv("Data/Assumptions.csv")
load_assumptions()