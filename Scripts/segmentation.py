import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Load dataset
df = pd.read_csv(r'c:/Users/X1 CARBON/desktop/Git_Project_01/energy_customer_data_analysis/data/energy_consumption_data.csv')

# 2. Select and scale numerical features
features = ['energy_consumption', 'monthly_income', 'household_size']
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features])

# 3. Fit K-Means with k=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)

# 4. Print cluster summary statistics to terminal
cluster_summary = df.groupby('cluster').agg(
    count=('customer_id', 'count'),
    avg_kwh=('energy_consumption', 'mean'),
    avg_income=('monthly_income', 'mean'),
    avg_household=('household_size', 'mean')
).reset_index()

print("--- Cluster Summary ---")
print(cluster_summary)

# 5. Generate and display scatter plot
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df, 
    x='monthly_income', 
    y='energy_consumption', 
    hue='cluster', 
    palette='Set1',
    alpha=0.7
)

plt.title('Customer Clusters: Energy Consumption vs. Monthly Income')
plt.xlabel('Monthly Income')
plt.ylabel('Energy Consumption (kWh)')
plt.legend(title='Cluster')
plt.tight_layout()

# Opens plot window in VS Code
plt.show()