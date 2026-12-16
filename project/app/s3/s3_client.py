from wsgiref.simple_server import server_version

import boto3
from pprint import pprint

from s3transfer import download

import settings

BUCKET_NAME = 'testing'


s3_client = boto3.client(
    service_name='s3',
    region_name=settings.AWS_REGION,
    endpoint_url=settings.AWS_ENDPOINT_URL_S3,
    aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
)

# CREATE - UPDATE
# v1
# target_file = 'sea_and_sun.jpeg'
# s3_client.upload_file('sea.jpg', BUCKET_NAME, target_file, )


# with open("index.html", "rb") as file:
#     s3_client.upload_fileobj(
#         file,
#         BUCKET_NAME,
#         target_file,
#         {
#             "ContentType": "image/jpeg",
#             "ContentDisposition": "inline",
#         },
#     )


# with open("index.html", "rb") as file:
#     target_file = "index.html"
#     s3_client.upload_fileobj(
#         file,
#         BUCKET_NAME,
#         target_file,
#         {
#             "ContentType": "text/html",
#             "ContentDisposition": "inline",
#         },
#     )


# READ
# list_of_files = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
# pprint(list_of_files)
# download
# s3_client.download_file(BUCKET_NAME, 'sea_and_sun.jpeg', 'sea_and_sun_downloaded.jpeg')

# DELETE
s3_client.delete_object(Bucket=BUCKET_NAME, Key='sea_and_sun.jpeg',)