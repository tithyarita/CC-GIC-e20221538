
import os
import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):

    # Get the S3 bucket name and object key
    s3_bucket = event['Records'][0]['s3']['bucket']['name']
    s3_key = event['Records'][0]['s3']['object']['key']

    # Get the file extension
    file_type = os.path.splitext(s3_key)[1][1:].lower()

    # Create the destination key
    new_s3_key = file_type + '/' + s3_key.split('/')[-1]

    # Copy the file into the new folder
    s3.copy_object(
        Bucket=s3_bucket,
        CopySource={'Bucket': s3_bucket, 'Key': s3_key},
        Key=new_s3_key
    )

    # Delete the original file
    s3.delete_object(
        Bucket=s3_bucket,
        Key=s3_key
    )

    # Count files in each folder
    folder_names = []

    response = s3.list_objects_v2(Bucket=s3_bucket)

    if 'Contents' in response:
        for obj in response['Contents']:

            # Skip folder objects
            if obj['Key'].endswith('/'):
                continue

            folder_name = obj['Key'].split('/')[0]

            if folder_name not in [f[0] for f in folder_names]:

                num_files = sum(
                    1 for _ in s3.list_objects_v2(
                        Bucket=s3_bucket,
                        Prefix=folder_name + '/'
                    ).get('Contents', [])
                )

                folder_names.append((folder_name, num_files))

    # Print file counts in CloudWatch
    for folder in folder_names:
        print('We have {} {} file(s).'.format(
            folder[1], folder[0]
        ))

    return folder_names
