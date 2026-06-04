import csv
import requests
import json

# Point to your live FastAPI server running in the other window
API_URL = "http://127.0.0.1:8000/process-steward/"

input_file = "messy_data.csv"
output_file = "clean_master_data.json"

print(f"Starting bulk MDM processing pipeline for: {input_file}\n")
cleaned_records = []

# 1. Read the messy CSV file row by row
with open(input_file, mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        raw_text = row['raw_vendor_text']
        print(f"Processing Raw Text: {raw_text}")
        
        # 2. Send it to your local FastAPI endpoint
        response = requests.post(API_URL, params={"raw_input": raw_text})
        
        if response.status_code == 200:
            cleaned_records.append(response.json())
            print("-> Successfully cleaned and validated.")
        else:
            print(f"-> Error processing row: {response.status_code}")

# 3. Save all the cleanly structured golden records into a JSON file
with open(output_file, mode='w') as out_file:
    json.dump(cleaned_records, out_file, indent=4)

print(f"\nBulk processing complete! Golden master records saved to: {output_file}")