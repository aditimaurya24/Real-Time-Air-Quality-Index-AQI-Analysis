import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
df=pd.read_csv(r"C:\Users\manoj prava dash\Downloads\3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69.csv")

# Convert 'last_update' to datetime
df['last_update'] = pd.to_datetime(df['last_update'], dayfirst=True)

# Set Seaborn style
sns.set(style="whitegrid")


# -----------------------------
# Exploring Data Analysis
# -----------------------------
print(df.head())
df.info()
print(df.describe())
print("\nMissing Values:\n",df.isnull().sum())
print("\nMissing Values:\n",df.isnull().sum().sum())
print(df.nunique())


# -----------------------------
# Graph Visualization
# -----------------------------

# 1. Pollution by Location(By Bar Chart)
plt.figure(figsize=(12, 6))
city_avg = df.groupby('city')['pollutant_avg'].mean().sort_values(ascending=False)
top_cities = city_avg.head(15)
top_cities_df = top_cities.reset_index()
top_cities_df.columns = ['city', 'pollutant_avg']
sns.barplot(data=top_cities_df, x='city', y='pollutant_avg', hue='city', palette="Reds_r", legend=False)
plt.xticks(rotation=45)
plt.title("Top 15 Cities by Average Pollution Level")
plt.xlabel("City")
plt.ylabel("Average Pollutant Level")
plt.tight_layout()
plt.show()

# 2. Map View – Geographic Plot(By Scatter Plot)
plt.figure(figsize=(12, 6))
scatter = plt.scatter(
df['longitude'], df['latitude'],
c=df['pollutant_avg'],
cmap='plasma',
s=60,
alpha=0.7,
edgecolor='k'
)
plt.colorbar(scatter, label='Average Pollutant Level')
plt.title('Geographic View of Pollution Levels')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()



# 3. Time Trend(By Heatmap)
df['hour'] = df['last_update'].dt.hour
top_cities = df.groupby('city')['pollutant_avg'].mean().sort_values(ascending=False).head(10).index
filtered_df = df[df['city'].isin(top_cities)]
heatmap_data = filtered_df.pivot_table(values='pollutant_avg', index='city', columns='hour', aggfunc='mean')
plt.figure(figsize=(12, 6))
sns.heatmap(heatmap_data, cmap='YlOrRd', linewidths=0.5, linecolor='gray', annot=True, fmt=".1f")
plt.title('Hourly Pollution Levels in Top 10 Cities', fontsize=16)
plt.xlabel('Hour of Day', fontsize=12)
plt.ylabel('City', fontsize=12)
plt.tight_layout()
plt.show()




# 4. Pollutant Breakdown(By Pie Chart)
pollutant_types = df.groupby('pollutant_id')['pollutant_avg'].mean().sort_values(ascending=False)
labels = pollutant_types.index
sizes = pollutant_types.values
plt.figure(figsize=(8, 8))
colors = sns.color_palette("viridis", len(labels))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors)
plt.title('Average Pollution Contribution by Pollutant Type')
plt.axis('equal')  
plt.tight_layout()
plt.show()

# 5. Alerts – High Pollution Peaks(By Line Chart)
threshold = df['pollutant_max'].quantile(0.95)
alerts = df[df['pollutant_max'] >= threshold]
alerts_sorted = alerts.sort_values(by='pollutant_max', ascending=False)
plt.figure(figsize=(12, 6))
sns.lineplot(data=alerts_sorted, x='pollutant_id', y='pollutant_max', marker='o', color='crimson')
plt.title('High Pollution Alerts (Top 5% Max Levels) by Pollutant')
plt.xlabel('Pollutant ID')
plt.ylabel('Maximum Pollution Level')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout
plt.show()
