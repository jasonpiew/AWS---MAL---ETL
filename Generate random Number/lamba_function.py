import json
import boto3
import random
import os
from datetime import datetime

s3 = boto3.client("s3")

# Replace with your actual bucket name
BUCKET_NAME = os.environ['s3_test_bucket_storage']

def lambda_handler(event, context):
    # Generate a random number
    rand_num = random.randint(1, 10000)
    
    # Create a directory path (folder in S3)
    directory = "test_random_number_data/"
    
    # Give each file a unique name (e.g. timestamp-based)
    file_key = f"{directory}random_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
    
    # Store the random number as JSON
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_key,
        Body=json.dumps({"random_number": rand_num}),
        ContentType="application/json"
    )
    
    return {
        "statusCode": 200,
        "body": f"Saved random number {rand_num} to s3://{BUCKET_NAME}/{file_key}"
    }
