# Analyzing India's Urban Mobility

An interactive **Tableau** dashboard suite and **Python** exploratory data analysis built on the **FairFare Ride Demand** dataset, uncovering ride demand patterns, fare distribution, surge pricing triggers, and 24-hour traffic delays across Indian cities.

![Tableau](https://img.shields.io/badge/Tableau-E97627?logo=tableau&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?logo=python&logoColor=white)

---

## Dashboard & Worksheet Breakdown (`FinalProjectG7.twb`)

- **Executive KPI Overview** — Glanceable KPI blocks for Fare, Surge Multiplier, Traffic Delay, and Peak Traffic Delay.
- **Market Demand & Revenue** — Geographic Market Demand Map and City Revenue comparison.
- **Temporal & Traffic Analysis** — Hourly Trends, 24-Hour Traffic Delay Timeline, Traffic Delay Heat Map, and Surge Heatmap.
- **Storytelling Views** — Cover Page, Dataset Overview, Ride Demand, Dashboard Walkthrough, and actionable Recommendations.

## Exploratory Visuals (Python EDA)

### Ride Demand: Hour of Day vs. City
![Hour vs City Demand](visualizations/hour_vs_city_demand.png)

### FairFare Dataset Overview & Metric Correlations
![Dataset Overview](visualizations/dataset_overview.png)

## Project Structure

```text
india-urban-mobility-tableau/
├── FinalProjectG7.twb                   # Main Tableau workbook
├── fairfare_ride_demand_dataset.xlsx    # Source FairFare ride-demand dataset
├── dataset_overview.py                  # Python EDA & chart generation script
├── requirements.txt                     # Python dependencies
└── visualizations/
    ├── hour_vs_city_demand.png          # Hourly demand heatmap by city
    └── dataset_overview.png             # Distributions & correlation heatmap
```

## How to Use

1. **Open the Tableau Workbook:** Launch `FinalProjectG7.twb` in Tableau Desktop (or Tableau Public) and link `fairfare_ride_demand_dataset.xlsx` if prompted.
2. **Re-run the Python EDA:**
   ```bash
   pip install -r requirements.txt
   python dataset_overview.py
   ```