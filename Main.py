import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from SRC.Forecast import forecast_revenue
from SRC.FCF import calculate_fcff
from SRC.Valuation import discount_cash_flows, terminal_value
from SRC.Sensitivity import dcf_sensitivity_analysis


# 1. Read CSV files
financials = pd.read_csv("Data/Financials.csv")
print(financials)
print(financials.columns)
assumptions = pd.read_csv("Data/Assumptions.csv")
print(assumptions)
print(assumptions.columns)

# 2. Assign variables from CSV
base_revenue = financials.loc[0, "Revenue"]
ebit = financials.loc[0, "EBIT"]
dep = financials.loc[0, "Depreciation"]
capex = financials.loc[0, "Capex"]
wc = financials.loc[0, "Changes_in_working_capital"]

growth = assumptions.loc[0, "Revenue_Growth"]
tax = assumptions.loc[0, "Tax_rate"]
wacc = assumptions.loc[0, "WACC"]
g = assumptions.loc[0, "Terminal_growth"]
shares = assumptions.loc[0, "Shares_outstanding"]
net_debt = assumptions.loc[0, "Net_debt"]

# 3. Forecast revenue
revenues = forecast_revenue(base_revenue, growth, years=5)

# 4. Calculate FCFF for each year
fcfs = []
for r in revenues:
    ebit_forecast = ebit * (r / base_revenue)
    fcff = calculate_fcff(ebit_forecast, tax, dep, capex, wc)
    fcfs.append(fcff)

# 5. Discount FCFFs
discounted_fcfs = discount_cash_flows(fcfs, wacc)

# 6. Terminal value
tv = terminal_value(fcfs[-1], wacc, g)
discounted_tv = tv / ((1 + wacc) ** len(fcfs))

# 7. Valuation
enterprise_value = sum(discounted_fcfs) + discounted_tv
equity_value = enterprise_value - net_debt
value_per_share = equity_value / shares

print("Intrinsic Value per Share:", round(value_per_share, 2))
wacc_range = np.arange(0.09, 0.14, 0.01)   # 9% to 13%
g_range = np.arange(0.02, 0.06, 0.01)      # 2% to 4%

sensitivity_results = dcf_sensitivity_analysis(
    fcfs,
    wacc_range,
    g_range,
    net_debt,
    shares
)

for key, value in sensitivity_results.items():
    print(f"WACC={key[0]}, g={key[1]} → Value/Share={value}")
rows = []
for (wacc, g), price in sensitivity_results.items():
    rows.append({
        "WACC": wacc,
        "Terminal_Growth": g,
        "Value_per_Share": price
    })

sensitivity_df = pd.DataFrame(rows)
pivot_table = sensitivity_df.pivot(
    index="WACC",
    columns="Terminal_Growth",
    values="Value_per_Share"
)

print(pivot_table)    
pivot_table.to_csv("Outputs/Sensitivity_Table.csv")



# Bar chart for DCF value
plt.figure(figsize=(5, 6))

plt.bar(
    ["Intrinsic Value per Share"],
    [value_per_share]
)

plt.ylabel("Value per Share")
plt.title("DCF Intrinsic Value per Share")

plt.text(
    0,
    value_per_share,
    f"{value_per_share:.2f}",
    ha="center",
    va="bottom",
    fontsize=10
)

plt.tight_layout()
plt.savefig("Charts/DCF_value.png")
plt.show()


# Sensitivity heatmap
plt.figure(figsize=(9, 6))


plt.imshow(pivot_table, aspect="auto")


plt.colorbar(label="Value per Share")


plt.xticks(
    range(len(pivot_table.columns)),
    [f"{g*100:.0f}%" for g in pivot_table.columns]
)
plt.yticks(
    range(len(pivot_table.index)),
    [f"{w*100:.0f}%" for w in pivot_table.index]
)

plt.xlabel("Terminal Growth Rate")
plt.ylabel("WACC")
plt.title("DCF Sensitivity Analysis (WACC vs Terminal Growth)")

for i in range(len(pivot_table.index)):
    for j in range(len(pivot_table.columns)):
        value = pivot_table.iloc[i, j]
        plt.text(
            j, i,
            f"{value:.1f}",
            ha="center",
            va="center",
            color="black",
            fontsize=9
        )

plt.tight_layout()
plt.savefig("Charts/sensitivity_heatmap_with_values.png")
plt.show()

