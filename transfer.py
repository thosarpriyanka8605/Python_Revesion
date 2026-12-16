import boto3

s3 = boto3.client("s3")
response = s3.list_buckets()

for bucket in response["Buckets"]:
   print(bucket["Name"])

root@ip-172-31-2-30:~/demo# cat demo.txt
hello guys 
how are you
root@ip-172-31-2-30:~/demo# cat transfer.py 
import boto3

s3 = boto3.client("s3")

source_bucket = "nbgdjcgsjdhsjdbs"
dest_bucket = "new-bucket-priyanka"

response = s3.list_objects_v2(Bucket=source_bucket)

if 'Contents' in response:

   for obj in response['Contents']:
     key = obj['Key']
     print(f"copying.............")

     copy_source = {
       "Bucket": source_bucket,
       "key": key
   }

     s3.copy_object(
       copysource =copy_source,
       bucket = dest_bucket,
       key = key
   )

   print("all object has been uploaded")

else:
  print("all object not uploaded")
