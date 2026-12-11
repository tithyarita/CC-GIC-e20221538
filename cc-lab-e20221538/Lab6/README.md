# Cloud Lab 6 — Processing Amazon S3 Events Using AWS Lambda

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

---

## 1. Overview

This lab demonstrates event-driven serverless processing with Amazon S3 and AWS Lambda. A Lambda function is automatically invoked when a file is uploaded to an S3 bucket. The function identifies the file extension, copies the file into a folder matching that extension, deletes the original object, and reports the number of files in each folder to Amazon CloudWatch Logs.

---

## 2. Lab Objectives

- Create an Amazon S3 bucket.
- Create an AWS Lambda function using Python.
- Configure an S3 event notification to invoke Lambda.
- Process S3 `ObjectCreated` events.
- Organize uploaded objects by file extension.
- Monitor function executions and log file counts using Amazon CloudWatch.
- Verify the event-driven workflow and clean up AWS resources.

---

## 3. AWS Services Used

| Service | Purpose |
|---|---|
| Amazon S3 | Stores uploaded files and sends object-creation events to Lambda. |
| AWS Lambda | Runs the Python code that organizes uploaded objects. |
| Amazon CloudWatch Logs | Records invocation details, file counts, and execution errors. |
| AWS IAM | Provides the Lambda execution role and service permissions through `LabRole`. |

---

## 4. Architecture

```text
File uploaded to S3
        |
        | S3 PUT/ObjectCreated event
        v
AWS Lambda function
        |
        +--> Copy object to <extension>/<filename>
        +--> Delete the original object
        +--> Count objects in each extension folder
        |
        v
Amazon CloudWatch Logs
```

For example, uploading `document.pdf` creates the object `pdf/document.pdf`.

---

## 5. Lab Implementation

### Task 1 — Create the S3 Bucket

Created an S3 general-purpose bucket in `us-east-1`.

The bucket used in this lab was:

- Bucket name: `my-bucket-901822193137`
- Region: US East (N. Virginia)

Amazon S3 Block Public Access was enabled, so the bucket did not need to be public for this serverless workflow.

**Screenshot:**

![S3 bucket containing organized folders](images/01-s3-organized.png)

### Task 2 — Create the Lambda Function

Created a Lambda function with the following configuration:

- Function name: `educative-lambda-function`
- Runtime: Python 3.12
- Architecture: `x86_64`
- Execution role: `LabRole`

The `LabRole` provides the permissions required for Lambda to read, copy, and delete S3 objects and write CloudWatch Logs.

### Task 3 — Configure the S3 Trigger

Added an S3 trigger to `educative-lambda-function`:

- Event source: Amazon S3
- Bucket: `my-bucket-901822193137`
- Event type: `s3:ObjectCreated:*`
- Invocation target: `educative-lambda-function`

After the trigger was configured, every new object added to the bucket triggered the Lambda function.

### Task 4 — Implement the Processing Logic

The implementation in [`lambda_function.py`](lambda_function.py) performs the following operations:

1. Reads the bucket name and object key from the S3 event.
2. Extracts the file extension and converts it to lowercase.
3. Creates a destination key with the extension as the folder name.
4. Copies the object from the original key to the new key.
5. Deletes the original object.
6. Lists the objects remaining in the bucket.
7. Counts the files in each extension folder.
8. Prints the counts in Amazon CloudWatch Logs.

The main processing logic is:

```python
s3_bucket = event['Records'][0]['s3']['bucket']['name']
s3_key = event['Records'][0]['s3']['object']['key']

file_type = os.path.splitext(s3_key)[1][1:].lower()
new_s3_key = file_type + '/' + s3_key.split('/')[-1]

s3.copy_object(
    Bucket=s3_bucket,
    CopySource={'Bucket': s3_bucket, 'Key': s3_key},
    Key=new_s3_key
)

s3.delete_object(Bucket=s3_bucket, Key=s3_key)
```

Objects without an extension are placed in a folder named from an empty extension value. For this lab, test files were uploaded with known extensions.

---

## 6. Testing and Results

### Test Procedure

1. Uploaded one or more files to the root of the S3 bucket.
2. Confirmed that the S3 `PUT` event invoked the Lambda function.
3. Opened the S3 bucket and checked the generated folders.
4. Opened the Lambda function's CloudWatch log group.
5. Verified the `START`, log message, and `END` records for each invocation.

### Test Results

The function organized the uploaded objects as follows:

| File Type | S3 Folder |
|---|---|
| PDF | `pdf/` |
| PNG | `png/` |
| TXT | `txt/` |

The S3 console showed the `pdf`, `png`, and `txt` folders after processing. CloudWatch recorded results such as:

```text
We have 1 pdf file(s).
We have 1 png file(s).
We have 1 txt file(s).
```

**Screenshot:**

![Lambda log events in Amazon CloudWatch](images/02-cloudwatch-logs.png)

The CloudWatch entries also include each invocation's request ID, duration, billed duration, memory size, and maximum memory used.

---

## 7. Verification

The implementation was considered successful because:

- The S3 trigger was automatically invoked after file uploads.
- The original uploaded object was moved to an extension-based folder.
- Files with the same extension were grouped in the same folder.
- CloudWatch received `START`, `END`, and `REPORT` records.
- The Lambda function printed the file count for each folder.
- The Lambda execution completed without a reported error.

---

## 8. Cleanup

To avoid unnecessary AWS charges and remove the lab resources:

1. Delete the test objects and extension folders from the S3 bucket.
2. Delete the S3 bucket.
3. Delete the `educative-lambda-function` Lambda function.
4. Remove the Lambda log group from CloudWatch Logs if no longer needed.
5. Verify that no other S3 event notifications remain configured.

The existing `LabRole` and AWS Academy learner environment resources should only be removed when allowed by the lab environment.

---

## 9. Conclusion

This lab demonstrated an event-driven serverless architecture using Amazon S3 and AWS Lambda. Uploading an object to S3 triggered the Lambda function through an S3 event notification. The function organized the object by file extension and provided processing information through Amazon CloudWatch Logs.

The exercise showed how AWS services can communicate without a continuously running application server. Amazon S3 handled storage and event generation, AWS Lambda performed the processing, and CloudWatch provided monitoring and execution logs.

---

**End of Lab 6 — Processing Amazon S3 Events Using AWS Lambda**