import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Load dataset
# -------------------------------
df = pd.read_csv('data/startup_funding.csv')

# -------------------------------
# Clean column names
# -------------------------------
df.columns = df.columns.str.strip()

# Rename important columns using index (safe method)
df.rename(columns={
    df.columns[1]: 'Date',
    df.columns[2]: 'StartupName',
    df.columns[3]: 'IndustryVertical',
    df.columns[5]: 'City',
    df.columns[6]: 'InvestorsName',
    df.columns[8]: 'AmountInvested'
}, inplace=True)

print("Columns after rename:", df.columns)

# -------------------------------
# Clean Amount column
# -------------------------------
df['AmountInvested'] = df['AmountInvested'].astype(str)
df['AmountInvested'] = df['AmountInvested'].str.replace(',', '')
df['AmountInvested'] = pd.to_numeric(df['AmountInvested'], errors='coerce')

# -------------------------------
# Clean Date column
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Year'] = df['Date'].dt.year

# -------------------------------
# Clean Industry Names (IMPORTANT)
# -------------------------------
df['IndustryVertical'] = df['IndustryVertical'].astype(str).str.lower()
df['IndustryVertical'] = df['IndustryVertical'].str.replace('-', '')
df['IndustryVertical'] = df['IndustryVertical'].str.replace(' ', '')

# Merge similar categories
df['IndustryVertical'] = df['IndustryVertical'].replace({
    'ecommerce': 'ecommerce',
    'ecommerceplatform': 'ecommerce',
    'ecom': 'ecommerce'
})

# -------------------------------
# Remove invalid rows
# -------------------------------
df = df.dropna(subset=['AmountInvested', 'IndustryVertical'])

# -------------------------------
# 1. Top Funded Sectors
# -------------------------------
top_sectors = (
    df.groupby('IndustryVertical')['AmountInvested']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))
top_sectors.plot(kind='bar')

plt.title("Top Funded Sectors", fontsize=14)
plt.xlabel("Sector")
plt.ylabel("Total Funding")
plt.xticks(rotation=30, ha='right')

plt.tight_layout()
plt.savefig("outputs/plots/top_sectors.png")
plt.show()

# -------------------------------
# 2. Year-wise Funding Trend
# -------------------------------
year_trend = df.groupby('Year')['AmountInvested'].sum()

plt.figure(figsize=(8,5))
year_trend.plot(marker='o')

plt.title("Year-wise Funding Trend")
plt.xlabel("Year")
plt.ylabel("Total Funding")
plt.grid()

plt.tight_layout()
plt.savefig("outputs/plots/year_trend.png")
plt.show()

# -------------------------------
# 3. Top Investors
# -------------------------------
df['InvestorsName'] = df['InvestorsName'].fillna("Unknown")

top_investors = df['InvestorsName'].value_counts().head(10)

plt.figure(figsize=(10,6))
top_investors.plot(kind='bar')

plt.title("Top Investors")
plt.xlabel("Investor")
plt.ylabel("Number of Investments")
plt.xticks(rotation=30, ha='right')

plt.tight_layout()
plt.savefig("outputs/plots/top_investors.png")
plt.show()

# -------------------------------
# 4. Top Startup Cities (EXTRA)
# -------------------------------
df['City'] = df['City'].fillna("Unknown")

top_cities = df['City'].value_counts().head(5)

plt.figure(figsize=(8,5))
top_cities.plot(kind='bar')

plt.title("Top Startup Cities")
plt.xlabel("City")
plt.ylabel("Number of Startups")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("outputs/plots/top_cities.png")
plt.show()

# -------------------------------
# Done
# -------------------------------
print("✅ Analysis Complete! Check outputs/plots/")