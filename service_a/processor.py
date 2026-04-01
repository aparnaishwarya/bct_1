import pandas as pd
import requests
import re

SERVICE_B_URL = "http://localhost:8080/api/users"

def is_valid_email(email):
    if not email or pd.isna(email):
        return False
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def process_csv(file_path):
    print(f"Processing file: {file_path}")

    df = pd.read_csv(file_path)
    valid_data = []

    for _, row in df.iterrows():
        if is_valid_email(row["email"]) and pd.notnull(row["age"]):
            valid_data.append({
                "name": row["name"],
                "email": row["email"],
                "age": int(row["age"])
            })

    print(f"Valid records: {len(valid_data)}")

    # Batch sending
    batch_size = 20
    for i in range(0, len(valid_data), batch_size):
        batch = valid_data[i:i + batch_size]

        try:
            response = requests.post(SERVICE_B_URL, json=batch)
            print(f"Batch {i//batch_size + 1} sent: {response.status_code}")
        except Exception as e:
            print("Error sending batch:", e)