# ================================
# Climate Trend Analyzer Project
# ================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# 1. Load Dataset
# -------------------------------
df = pd.read_csv('data/GlobalTemperatures.csv')

# -------------------------------
# 2. Data Preprocessing
# -------------------------------
df['dt'] = pd.to_datetime(df['dt'])

# Extract Year & Month
df['Year'] = df['dt'].dt.year
df['Month'] = df['dt'].dt.month

# Remove missing values
df = df.dropna(subset=['LandAverageTemperature'])

# -------------------------------
# 3. Yearly Trend Analysis
# -------------------------------
yearly_temp = df.groupby('Year')['LandAverageTemperature'].mean().reset_index()

# Rolling Average (Smooth curve)
yearly_temp['RollingAvg'] = yearly_temp['LandAverageTemperature'].rolling(window=10).mean()

# -------------------------------
# 4. Anomaly Detection
# -------------------------------
mean_temp = yearly_temp['LandAverageTemperature'].mean()
std_temp = yearly_temp['LandAverageTemperature'].std()

threshold = 2

yearly_temp['Anomaly'] = abs(yearly_temp['LandAverageTemperature'] - mean_temp) > (threshold * std_temp)

# Extract anomaly years
anomalies = yearly_temp[yearly_temp['Anomaly'] == True]

print("\n🔍 Anomalous Years:")
print(anomalies[['Year', 'LandAverageTemperature']])

# -------------------------------
# 5. Plot Temperature Trend
# -------------------------------
plt.figure(figsize=(12,6))

plt.plot(yearly_temp['Year'], yearly_temp['LandAverageTemperature'], 
         label='Yearly Avg Temp', alpha=0.5)

plt.plot(yearly_temp['Year'], yearly_temp['RollingAvg'], 
         color='red', label='10-Year Rolling Avg', linewidth=2)

# Highlight anomalies
plt.scatter(anomalies['Year'], anomalies['LandAverageTemperature'], 
            color='black', label='Anomalies', zorder=5)

plt.title('Global Temperature Trend with Anomaly Detection')
plt.xlabel('Year')
plt.ylabel('Temperature (°C)')
plt.legend()
plt.grid(True)

# Save graph
plt.savefig('outputs/temperature_trend.png')
plt.show()

# -------------------------------
# 6. Heatmap (Seasonal Pattern)
# -------------------------------
pivot = df.pivot_table(
    values='LandAverageTemperature',
    index='Month',
    columns='Year'
)

plt.figure(figsize=(15,8))
sns.heatmap(pivot, cmap='coolwarm')

plt.title('Monthly Temperature Heatmap Over Years')
plt.xlabel('Year')
plt.ylabel('Month')

# Save heatmap
plt.savefig('outputs/heatmap.png')
plt.show()

# -------------------------------
# 7. Insights
# -------------------------------
print("\n📊 --- INSIGHTS ---")

print("1. Overall temperature trend is increasing over years.")

print("2. Recent years show higher temperature compared to early years.")

print("3. Detected anomaly years indicate unusual climate behavior.")

print("4. Heatmap shows seasonal variations and warming patterns.")