import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (15, 12)

def generate_overview(file_path):
    print(f"Reading dataset: {file_path}")
    df = pd.read_excel(file_path)
    
    # Create a directory for output if it doesn't exist
    output_dir = "visualizations"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Summary Statistics Visualization (Table-like or just prints)
    print("\n--- Basic Information ---")
    print(f"Total Rows: {df.shape[0]}")
    print(f"Total Columns: {df.shape[1]}")
    
    # Create a figure with multiple subplots
    fig, axes = plt.subplots(3, 2, figsize=(18, 18))
    fig.suptitle('Dataset Overview: FairFare Ride Demand', fontsize=20, fontweight='bold')

    # 1. Missing Values
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if not missing.empty:
        sns.barplot(x=missing.index, y=missing.values, ax=axes[0, 0], palette="viridis")
        axes[0, 0].set_title('Missing Values Count', fontsize=14)
        axes[0, 0].set_ylabel('Count')
    else:
        axes[0, 0].text(0.5, 0.5, 'No Missing Values', ha='center', va='center', fontsize=14)
        axes[0, 0].set_title('Missing Values', fontsize=14)

    # 2. City Distribution
    sns.countplot(data=df, x='City', ax=axes[0, 1], palette="magma", order=df['City'].value_counts().index)
    axes[0, 1].set_title('Distribution of Rides by City', fontsize=14)
    axes[0, 1].tick_params(axis='x', rotation=45)

    # 3. Final Fare Distribution
    sns.histplot(df['Final_Fare'], kde=True, ax=axes[1, 0], color='skyblue')
    axes[1, 0].set_title('Distribution of Final Fare', fontsize=14)
    axes[1, 0].set_xlabel('Fare (INR)')

    # 4. Ride Type Distribution
    sns.countplot(data=df, x='Ride_Type', ax=axes[1, 1], palette="rocket", order=df['Ride_Type'].value_counts().index)
    axes[1, 1].set_title('Distribution of Ride Types', fontsize=14)

    # 5. Weather Distribution
    sns.countplot(data=df, x='Weather', ax=axes[2, 0], palette="coolwarm", order=df['Weather'].value_counts().index)
    axes[2, 0].set_title('Distribution of Weather Conditions', fontsize=14)

    # 6. Correlation Heatmap (Numerical columns only)
    numerical_cols = df.select_dtypes(include=['float64', 'int64']).columns
    # Filter to most interesting columns to keep it clean
    interest_cols = ['Ride_Distance_KM', 'Available_Drivers', 'Demand_Level', 'Surge_Multiplier', 
                     'Final_Fare', 'Traffic_Delay', 'Cancellation_Probability']
    corr = df[interest_cols].corr()
    sns.heatmap(corr, annot=True, cmap='RdBu_r', center=0, ax=axes[2, 1])
    axes[2, 1].set_title('Correlation Heatmap (Key Metrics)', fontsize=14)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    
    # Save the main overview
    overview_path = os.path.join(output_dir, 'dataset_overview.png')
    plt.savefig(overview_path)
    print(f"\nMain overview saved to: {overview_path}")
    
    # Bonus: Time of Day Heatmap (Hour vs City)
    plt.figure(figsize=(12, 6))
    pivot_df = df.groupby(['City', 'Hour_of_Day']).size().unstack(fill_value=0)
    sns.heatmap(pivot_df, cmap="YlGnBu")
    plt.title('Ride Demand: Hour of Day vs City', fontsize=16)
    time_city_path = os.path.join(output_dir, 'hour_vs_city_demand.png')
    plt.savefig(time_city_path)
    print(f"Demand heatmap saved to: {time_city_path}")

    plt.show()

if __name__ == "__main__":
    file = 'fairfare_ride_demand_dataset.xlsx'
    if os.path.exists(file):
        generate_overview(file)
    else:
        print(f"Error: {file} not found.")
