import pandas as pd
import requests

# Web page containing public table data
url = "https://www.worldometers.info/world-population/population-by-country/"

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Download page source
response = requests.get(url, headers=headers)

# Read HTML tables
tables = pd.read_html(response.text)

# Select first table
df = tables[0]

# Show result
print("Number of tables found:", len(tables))
print(df.head())

# Save to CSV
df.to_csv("task3_population_table.csv", index=False, encoding="utf-8-sig")

print("Table saved to task3_population_table.csv")
