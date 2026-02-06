from pymongo import MongoClient
import json

# Connect to MongoDB (local instance)
client = MongoClient("mongodb://localhost:27017/")

# Select a database
db = client["tpnosql"]

# Select a collection for European countries
collection = db["european_countries"]

# Clear existing data (optional - remove if you want to keep existing data)
collection.delete_many({})
print("Cleared existing data from collection")

# Read the European energy data
print("Reading europe-energy-data.json...")
with open('europe-energy-data.json', 'r', encoding='utf-8') as f:
    european_data = json.load(f)

# Insert each European country as a separate document
print(f"Inserting {len(european_data)} European countries into MongoDB...")
inserted_count = 0

for country_name, country_data in european_data.items():
    # Create a document with the country name and its data
    document = {
        "country": country_name,
        "data": country_data["data"]
    }
    collection.insert_one(document)
    inserted_count += 1
    print(f"Inserted: {country_name}")

print(f"\n✓ Successfully inserted {inserted_count} countries into MongoDB")
print(f"Database: tpnosql")
print(f"Collection: european_countries")

# Show some statistics
total_docs = collection.count_documents({})
print(f"\nTotal documents in collection: {total_docs}")

# Show a sample document
sample = collection.find_one({"country": "France"})
if sample:
    print(f"\nSample document (France):")
    print(f"- Country: {sample['country']}")
    print(f"- Number of data points: {len(sample['data'])}")
    if sample['data']:
        print(f"- First year: {sample['data'][0]['year']}")
        print(f"- Last year: {sample['data'][-1]['year']}")

# Close the connection
client.close()
print("\n✓ Connection closed")