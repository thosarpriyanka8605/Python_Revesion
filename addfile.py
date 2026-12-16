import boto3

s3 = boto3.client("s3")

bucket_name = "nbgdjcgsjdhsjdbs"
file_name = "demo.txt"

#s3 upload.file(file_name, bucket_name, new_file_nsme_for_bucket+)

s3.upload_file(file_name, bucket_name, "backup-demo.txt")

print("your file is uploaded.............")
