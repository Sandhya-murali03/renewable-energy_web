import pandas as pd
import numpy as np
import random
from datetime import timedelta

def generate_renewable_data():
    np.random.seed(42)
    
    # Base configuration
    energy_types = ["Solar", "Wind", "Hydropower", "Geothermal", "Biomass"]
    states = ["California", "Texas", "New York", "Washington", "Nevada"]
    years = [2023, 2024, 2025]
    
    # Generate dates (daily records for multiple plants)
    start_date = pd.to_datetime("2023-01-01")
    end_date = pd.to_datetime("2025-12-31")
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    
    for i in range(10):  # 10 hypothetical plants
        plant_type = random.choice(energy_types)
        state = random.choice(states)
        plant_name = f"{state} {plant_type} Plant {i+1}"
        installed_capacity_mw = np.random.randint(50, 500)
        
        for d in date_range:
            year = d.year
            
            # Common fields
            efficiency = np.random.uniform(15.0, 95.0)
            generation_mw = installed_capacity_mw * (efficiency / 100) * np.random.uniform(0.8, 1.2)
            downtime_hours = np.clip(np.random.normal(1, 2), 0, 24) if np.random.rand() > 0.8 else 0
            revenue = generation_mw * np.random.uniform(40, 80) # $ per MW
            operational_cost = installed_capacity_mw * np.random.uniform(10, 20) + (downtime_hours * 100)
            profit = revenue - operational_cost
            co2_saved = generation_mw * 0.7 # Approx tons per MW
            performance_score = min(max((efficiency * 0.7) - (downtime_hours * 2) + np.random.uniform(10, 20), 0), 100)
            alert_count = 1 if downtime_hours > 5 else (1 if np.random.rand() > 0.95 else 0)
            
            row = {
                "Date": d,
                "Year": year,
                "Location": state,
                "Plant Name": plant_name,
                "Energy Type": plant_type,
                "Installed Capacity (MW)": installed_capacity_mw,
                "Energy Generated (MW)": round(generation_mw, 2),
                "Efficiency (%)": round(efficiency, 2),
                "Downtime Hours": round(downtime_hours, 2),
                "Revenue": round(revenue, 2),
                "Operational Cost": round(operational_cost, 2),
                "Profit": round(profit, 2),
                "CO2 Saved": round(co2_saved, 2),
                "Performance Score": round(performance_score, 2),
                "Alert Count": alert_count,
                # Source-specific placeholders initialized to NaN
                "Solar Irradiance": np.nan,
                "Panel Efficiency": np.nan,
                "Wind Speed": np.nan,
                "Turbine Efficiency": np.nan,
                "Water Flow Rate": np.nan,
                "Reservoir Level": np.nan,
                "Heat Extraction Rate": np.nan,
                "Feedstock Availability": np.nan
            }
            
            # Source-Specific logic
            if plant_type == "Solar":
                row["Solar Irradiance"] = round(np.random.uniform(3, 8), 2)
                row["Panel Efficiency"] = round(efficiency, 2)
            elif plant_type == "Wind":
                row["Wind Speed"] = round(np.random.normal(15, 5), 2)
                row["Turbine Efficiency"] = round(efficiency, 2)
            elif plant_type == "Hydropower":
                row["Water Flow Rate"] = round(np.random.uniform(500, 2000), 2)
                row["Reservoir Level"] = round(np.random.uniform(50, 100), 2)
            elif plant_type == "Geothermal":
                row["Heat Extraction Rate"] = round(np.random.uniform(200, 500), 2)
            elif plant_type == "Biomass":
                row["Feedstock Availability"] = round(np.random.uniform(50, 100), 2)
                
            data.append(row)

    df = pd.DataFrame(data)
    df.to_csv("renewable_data.csv", index=False)
    print(f"Dataset generated successfully! Shape: {df.shape}")

if __name__ == "__main__":
    generate_renewable_data()
