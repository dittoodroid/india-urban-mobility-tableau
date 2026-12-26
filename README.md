# Analyzing India's Urban Mobility (Tableau + Python EDA)

Interactive Tableau workbook and Python exploratory data analysis built on the **FairFare Ride Demand** dataset, examining urban ride demand, fare pricing, surge multipliers, and traffic delays across Indian cities.

## Key Dashboards & Worksheets (FinalProjectG7.twb)
- **Executive & KPI Overview:** Summary KPIs for Fare, Surge Multiplier, Traffic Delay, and Peak Traffic Delay.
- **Market Demand & Revenue:** Geographic Market Demand Map and City Revenue breakdown.
- **Temporal & Traffic Analysis:** Hourly Trends, 24-Hour Traffic Delay Timeline, Traffic Delay Heat Map, and Surge Heatmap.
- **Data Storytelling & Recommendations:** Dataset Overview, Dashboard Walkthrough, Ride Demand view, and actionable suggestions.

## Exploratory Visuals (Python)

### Ride Demand: Hour of Day vs City
![Hour vs City Demand](visualizations/hour_vs_city_demand.png)

### FairFare Dataset Overview
![Dataset Overview](visualizations/dataset_overview.png)

## Project Structure
- `FinalProjectG7.twb` — Main Tableau workbook with all dashboards and worksheets.
- `fairfare_ride_demand_dataset.xlsx` — Source ride-demand dataset.
- `dataset_overview.py` — Python script to generate summary statistics, correlation heatmap, and demand visuals.
- `visualizations/` — Exported PNG charts from the exploratory analysis.

## How to Use
1. **Tableau:** Open `FinalProjectG7.twb` in Tableau Desktop (or Tableau Public) and point the data source to `fairfare_ride_demand_dataset.xlsx` if prompted.
2. **Python EDA:**
   ```bash
   pip install -r requirements.txt
   python dataset_overview.py
   ```