import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

CHEMSPIDER_API_KEY = os.getenv("CHEMSPIDER_API_KEY")
BASE_URL = "https://api.rsc.org/compounds/v1"

if not CHEMSPIDER_API_KEY:
    raise ValueError("CHEMSPIDER_API_KEY is missing. Please add it to your .env file.")


class ChemSpiderResult:
    def __init__(self, compound_name: str, query_id: str, compound_ids: list[int]):
        self.compound_name = compound_name
        self.query_id = query_id
        self.compound_ids = compound_ids

    def display_summary(self):
        print("=" * 50)
        print(f"Compound Name : {self.compound_name}")
        print(f"Query ID      : {self.query_id}")
        print(f"Matches Found : {len(self.compound_ids)}")
        print(f"Compound IDs  : {self.compound_ids[:10]}")
        print("=" * 50)

    @staticmethod
    def fetch_compound_ids(compound_name: str, max_retries: int = 5):
        headers = {
            "apikey": CHEMSPIDER_API_KEY,
            "Content-Type": "application/json",
        }

        try:
            
            filter_response = requests.post(
                f"{BASE_URL}/filter/name",
                json={"name": compound_name},
                headers=headers,
                timeout=30,
            )
            filter_response.raise_for_status()
            query_id = filter_response.json().get("queryId")

            if not query_id:
                print("No queryId returned from ChemSpider.")
                return None

           
            for _ in range(max_retries):
                status_res = requests.get(
                    f"{BASE_URL}/filter/{query_id}/status",
                    headers={"apikey": CHEMSPIDER_API_KEY},
                    timeout=30,
                )
                status_res.raise_for_status()
                status_data = status_res.json()

                if status_data.get("status") == "Complete":
                    results_res = requests.get(
                        f"{BASE_URL}/filter/{query_id}/results",
                        headers={"apikey": CHEMSPIDER_API_KEY},
                        timeout=30,
                    )
                    results_res.raise_for_status()
                    compound_ids = results_res.json().get("results", [])
                    return ChemSpiderResult(compound_name, query_id, compound_ids)

                time.sleep(1)

            print("Search timed out before results were ready.")
            return None

        except requests.exceptions.RequestException as e:
            print(f"Network or API error: {e}")
            return None


if __name__ == "__main__":
    result = ChemSpiderResult.fetch_compound_ids("aspirin")
    if result:
        result.display_summary()