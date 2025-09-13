
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/google_ads_data.csv")

# Calculate KPIs
df["CTR"] = df["Clicks"] / df["Impressions"]
df["CPC"] = df["Cost"] / df["Clicks"]
df["ROI"] = (df["Conversions"] * 50 - df["Cost"]) / df["Cost"]

print("Campaign Performance Summary:\n", df)

# Plot CPC by Campaign
plt.figure(figsize=(6,4))
df.plot(x="Campaign", y="CPC", kind="bar", legend=False)
plt.ylabel("Cost per Click (CPC)")
plt.title("CPC by Campaign")
plt.tight_layout()
plt.savefig("charts/cpc_by_campaign.png")
plt.close()

# Plot CTR trend
plt.figure(figsize=(6,4))
df.plot(x="Campaign", y="CTR", kind="line", marker="o", legend=False)
plt.ylabel("Click Through Rate (CTR)")
plt.title("CTR Trend by Campaign")
plt.tight_layout()
plt.savefig("charts/ctr_trend.png")
plt.close()
