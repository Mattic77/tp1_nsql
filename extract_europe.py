import json

# List of European countries
european_countries = [
    "Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus", "Belgium",
    "Bosnia and Herzegovina", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Czech Republic",
    "Denmark", "Estonia", "Finland", "France", "Georgia", "Germany", "Greece", "Hungary",
    "Iceland", "Ireland", "Italy", "Kosovo", "Latvia", "Liechtenstein", "Lithuania",
    "Luxembourg", "Malta", "Moldova", "Monaco", "Montenegro", "Netherlands", "North Macedonia",
    "Norway", "Poland", "Portugal", "Romania", "Russia", "San Marino", "Serbia", "Slovakia",
    "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "United Kingdom",
    "Vatican City"
]

# Read the original JSON file
print("Reading owid-energy-data.json...")
with open('owid-energy-data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Filter for European countries only
european_data = {country: data[country] for country in data if country in european_countries}

# Write to new file
print(f"Found {len(european_data)} European countries in the dataset")
print("Creating europe-energy-data.json...")
with open('europe-energy-data.json', 'w', encoding='utf-8') as f:
    json.dump(european_data, f, indent=4)

print("Done! European countries extracted to europe-energy-data.json")
print(f"\nCountries included: {', '.join(sorted(european_data.keys()))}")
