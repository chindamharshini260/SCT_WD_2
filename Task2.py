import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_346039/API_SP.POP.TOTL_DS2_en_csv_v2_346039.csv",
    skiprows=4
)

# Basic information
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# Select 2023 population data
population = df[['Country Name', '2023']].dropna()

# Top 10 countries by population
top10 = population.sort_values(by='2023', ascending=False).head(10)

print("\nTop 10 Countries by Population:")
print(top10)

# Bar Chart
plt.figure(figsize=(10, 6))
plt.bar(top10['Country Name'], top10['2023'])
plt.title('Top 10 Countries by Population (2023)')
plt.xlabel('Country')
plt.ylabel('Population')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Histogram
plt.figure(figsize=(8, 5))
plt.hist(population['2023'], bins=20)
plt.title('Population Distribution (2023)')
plt.xlabel('Population')
plt.ylabel('Number of Countries')
plt.show()