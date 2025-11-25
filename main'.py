import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Sample dataset embedded directly in code ---
data = {
    'Year': [1957, 1958, 1959, 1961, 1961, 1962, 1965, 1969, 1971, 1975, 1981, 1990, 2000, 2010, 2020],
    'Country': ['USSR', 'USSR', 'USSR', 'US', 'USSR', 'US', 'USSR', 'US', 'US', 'USSR', 'US', 'US', 'US', 'US', 'SpaceX'],
    'Outcome': ['Success', 'Success', 'Success', 'Success', 'Failure', 'Success', 'Success', 'Success', 'Failure', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success'],
    'Company': ['Sputnik', 'Sputnik', 'Luna', 'NASA', 'Sputnik', 'NASA', 'USSR', 'NASA', 'USSR', 'USSR', 'NASA', 'NASA', 'NASA', 'NASA', 'SpaceX']
}

df = pd.DataFrame(data)

# --- Aggregate total missions per year ---
missions_per_year = df.groupby('Year').size().reset_index(name='Missions')

# --- Successful missions per country ---
success_df = df[df['Outcome'] == 'Success']
success_per_country_year = success_df.groupby(['Year', 'Country']).size().reset_index(name='Successful_Missions')

# --- Plotting ---
sns.set(style="whitegrid")

# Total missions per year
plt.figure(figsize=(10,6))
sns.lineplot(data=missions_per_year, x='Year', y='Missions', marker='o', color='blue')
plt.title("Total Space Missions per Year")
plt.xlabel("Year")
plt.ylabel("Number of Missions")
plt.show()

# Successful missions per country
plt.figure(figsize=(12,6))
sns.lineplot(data=success_per_country_year, x='Year', y='Successful_Missions', hue='Country', marker='o')
plt.title("Successful Space Missions by Country Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Successful Missions")
plt.legend(title='Country')
plt.show()