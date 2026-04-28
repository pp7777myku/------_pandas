import pandas as pd

# Load dataset
df = pd.read_csv("power.csv")

# Normalize country names
df["country"] = df["country"].astype(str).str.strip()

# Filter conditions
countries = ["Latvia", "Lithuania", "Estonia"]
categories = [4, 12, 21]

filtered = df[
    (df["country"].isin(countries)) &
    (df["year"] >= 2005) &
    (df["year"] <= 2010) &
    (df["category"].isin(categories)) &
    (df["quantity"] > 0)
]

# Calculate total consumption
total_quantity = filtered["quantity"].sum()

# Save result with summary header
output_file = "task2_filtered_result_with_total.csv"

with open(output_file, "w", encoding="utf-8-sig") as f:
    f.write(f"Total consumption (Baltic countries, categories 4/12/21, 2005-2010):,{total_quantity}\n")
    filtered.to_csv(f, index=False)

# Print final result
print("Total consumption of Baltic countries (Latvia, Lithuania, Estonia)")
print("Categories: 4, 12, 21")
print("Period: 2005-2010")
print("Negative quantity values excluded")
print("-" * 50)
print("Final total:", total_quantity)
print("Filtered data saved to:", output_file)
