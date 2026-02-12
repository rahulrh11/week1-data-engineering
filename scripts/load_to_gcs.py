from google.cloud import storage
from datetime import datetime
def run_gcs_load():
    print("Uploading files to GCS...")

BUCKET_NAME = "storypointsai-week1-rahul"
today = datetime.utcnow().strftime("%Y-%m-%d")

client = storage.Client()
bucket = client.bucket(BUCKET_NAME)

def upload(local_file, gcs_path):
    blob = bucket.blob(gcs_path)
    blob.upload_from_filename(local_file)
    print(f"Uploaded {local_file}")

upload("../data/processed/clickstream_clean.csv",
       f"clickstream/ingest_date={today}/clickstream_clean.csv")

upload("../data/processed/transactions_clean.csv",
       f"transactions/ingest_date={today}/transactions_clean.csv")


if __name__ == "__main__":
    run_gcs_load()
