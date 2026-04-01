import pandas as pd
import random
from faker import Faker
import os

fake = Faker()

def generate_csv(file_path="data/input.csv"):
    os.makedirs("data", exist_ok=True)

    data = []

    for i in range(120):
        name = fake.name()

        email_type = random.choice(["valid", "missing", "invalid"])
        if email_type == "valid":
            email = fake.email()
        elif email_type == "missing":
            email = ""
        else:
            email = "invalid-email"

        age = random.choice([random.randint(18, 60), None])

        data.append({
            "name": name,
            "email": email,
            "age": age
        })

    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
    print(f"CSV generated at {file_path}")