from extract_api import run_extract_api
from transform_clickstream import run_clickstream_transform
from transform_transactions import run_transactions_transform
from load_to_gcs import run_gcs_load

def main():
    print("Starting Data Pipeline...\n")

    run_extract_api()
    run_clickstream_transform()
    run_transactions_transform()
    run_gcs_load()

    print("\n Pipeline Finished Successfully!")

if __name__ == "__main__":
    main()
