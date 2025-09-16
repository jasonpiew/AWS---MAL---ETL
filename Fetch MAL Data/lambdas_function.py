import requests
import time
import json
import boto3
from datetime import datetime
import os

# Initialize S3 client
s3 = boto3.client('s3')

# Get bucket name from environment variable
BUCKET_NAME = os.environ['s3_test_bucket_storage']

def lambda_handler(event, context):
    BASE_URL = "https://api.jikan.moe/v4/top/anime"  # Fixed URL (no trailing spaces)
    anime_full_json = []

    # Fetch top anime from 10 pages
    for page in range(1, 11):
        print(f"Fetching page {page}...")
        try:
            response = requests.get(
                BASE_URL,
                params={"page": page},
                timeout=10
            )
            time.sleep(1)  # Respect API rate limits
            response.raise_for_status()
            data = response.json()
            anime_list = data.get("data", [])
            anime_full_json.extend(anime_list)
            print(f"Page {page}: Fetched {len(anime_list)} entries")
        except Exception as e:
            print(f"Error on page {page}: {e}")
            continue

    # Define S3 key (file path) — store inside "MAL_Anime_Json/" directory
    file_key = f"MAL_Anime_Json/top_anime_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"

    # Upload to S3
    try:
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_key,
            Body=json.dumps(anime_full_json, indent=2, ensure_ascii=False, default=str),
            ContentType="application/json"
        )
        print(f"✅ Successfully saved to s3://{BUCKET_NAME}/{file_key}")
    except Exception as e:
        print(f"❌ Failed to upload to S3: {e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Failed to upload to S3", "details": str(e)})
        }

    # Return success response
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"Successfully saved {len(anime_full_json)} anime records.",
            "s3_location": f"s3://{BUCKET_NAME}/{file_key}"
        }, ensure_ascii=False)
    }