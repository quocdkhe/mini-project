# upload_s3.py

import boto3
import uuid
from fastapi import UploadFile
from os import getenv

from dotenv import load_dotenv
load_dotenv()

s3 = boto3.client('s3',
    endpoint_url = f'https://{getenv("ACCOUNT_ID")}.r2.cloudflarestorage.com',
    aws_access_key_id = f'{getenv("ACCESS_KEY_ID")}',
    aws_secret_access_key = f'{getenv("SECRET_ACCESS_KEY")}',
    region_name="auto"
)

BUCKET = getenv("R2_BUCKET")

def upload_file_to_s3(file: UploadFile, folder="quocdk"):
    extension = file.filename.split(".")[-1]
    key = f"{folder}/{uuid.uuid4()}.{extension}"

    s3.upload_fileobj(
        file.file,
        BUCKET,
        key,
        ExtraArgs={"ACL": "public-read", "ContentType": file.content_type},
    )
    url = f'{getenv("CLOUDFLARE_BUCKET_BASED_URL")}/{key}'
    return url
