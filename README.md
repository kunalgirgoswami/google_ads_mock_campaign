
# Google Ads Mock Campaign Analysis

## Overview
This project simulates a Google Ads campaign dataset and demonstrates how to analyze marketing performance using **Python** and **Pandas**.

## Dataset
The dataset (`google_ads_data.csv`) includes mock data for 5 campaigns with:
- Impressions
- Clicks
- Cost
- Conversions

## Analysis
The script (`analysis.py`) calculates:
- **CTR (Click Through Rate)** = Clicks / Impressions
- **CPC (Cost Per Click)** = Cost / Clicks
- **ROI (Return on Investment)** = (Conversions * 50 - Cost) / Cost

## Visualizations
The script generates charts in the `charts/` folder:
- `cpc_by_campaign.png`: Cost per Click comparison
- `ctr_trend.png`: CTR trend across campaigns

## Skills Demonstrated
- Python programming
- Data analysis with Pandas
- Data visualization with Matplotlib
- Marketing analytics (CTR, CPC, ROI)

## How to Run
1. Clone this repository
2. Install requirements (`pip install pandas matplotlib`)
3. Run the analysis script:
   ```bash
   python scripts/analysis.py
   ```
4. Check the `charts/` folder for generated visualizations.

---
This project shows practical **data analytics skills** in a digital marketing context, highly relevant to business decision-making.
