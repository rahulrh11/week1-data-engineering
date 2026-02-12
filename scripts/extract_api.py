import os
import requests
from dotenv import load_dotenv
from datetime import datetime

def run_extract_api():
    print("Running extract ...")

load_dotenv()
API_KEY = os.getenv("API_KEY")

today = datetime.utcnow().strftime("%Y-%m-%d")

url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    if data["result"] == "success":
        folder_path = f"../data/raw/api_currency/{today}"
        os.makedirs(folder_path, exist_ok=True)

        with open(f"{folder_path}/rates.json", "w") as f:
            f.write(response.text)

        print("Currency API data saved!")
    else:
        print("API returned error:", data)
else:
    print("WARNING: Failed to fetch currency rates")


if __name__ == "__main__":
    run_extract_api()

