import pandas as pd

# Load the CSV (skip metadata rows)
file_path = "/content/API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
df = pd.read_csv(file_path, skiprows=4)

# Preview the data
df.head()
# Keep only necessary columns
pop_2022 = df[['Country Name', '2022']].dropna()
pop_2022.columns = ['Country', 'Population']
import matplotlib.pyplot as plt
import seaborn as sns

# Plot histogram
plt.figure(figsize=(10, 6))
sns.histplot(pop_2022['Population'] / 1e6, bins=30, kde=True, color='skyblue')

# Add titles and labels
plt.title('Distribution of Country Populations (2022)', fontsize=14)
plt.xlabel('Population (Millions)', fontsize=12)
plt.ylabel('Number of Countries', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()
