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

## 8. Questions and Answers

### 1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

1. In the AWS Management Console, the user uploads a file to the S3 bucket.
2. **Amazon S3** receives the file and creates an object at the bucket's root.
3. S3 generates a `s3:ObjectCreated:Put` event for the new object.
4. The S3 bucket event notification invokes the **AWS Lambda** function `educative-lambda-function`.
5. **AWS Lambda** receives the event and reads the bucket name and object key from `event['Records'][0]['s3']`.
6. Lambda uses the temporary credentials of the **AWS IAM** execution role `LabRole`.
7. The function extracts the file extension, for example `.pdf` becomes `pdf`.
8. Lambda uses `s3.copy_object` to copy the file to a key such as `pdf/document.pdf`.
9. Lambda uses `s3.delete_object` to remove the original object at the root.
10. Lambda lists the objects in the bucket and counts the files in each extension folder.
11. The function uses `print()` to send messages such as `We have 1 pdf file(s).`
12. **Amazon CloudWatch Logs** receives the Lambda output and stores it in the function's log group.

The main AWS services involved are Amazon S3, AWS Lambda, AWS IAM, and Amazon CloudWatch Logs.

### 2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

The trigger was limited to **PUT** events because the function should react when a user uploads a new file to the bucket. A console upload creates a `s3:ObjectCreated:Put` event.

**All object create events** includes PUT, POST, copy, and completed multipart upload events. If the Lambda function is invoked for objects it creates with `copy_object`, the copied object could trigger the function again. In this function, an object already moved into a folder might be copied to the same extension folder and then deleted by the original-key operation. The extra invocations could therefore process the same objects repeatedly and cause lost files or unnecessary Lambda executions.

The PUT-only trigger helps limit the workflow to external uploads and prevents the function's own organization operations from triggering it.

### 3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

The `LabRole` needs:

1. **S3 read, copy, list, and delete permissions** for the target bucket. In practice, the function requires `s3:CopyObject`, `s3:DeleteObject`, `s3:GetObject`, and `s3:ListBucket`. The exact AWS IAM permissions and bucket resource settings must allow the function to copy and delete objects and list the bucket.
2. **CloudWatch Logs permissions** to create log groups and streams and write log events. These permissions commonly include `logs:CreateLogGroup`, `logs:CreateLogStream`, and `logs:PutLogEvents`.

When a Lambda function is invoked, AWS IAM provides credentials for `LabRole`, and the function is denied if one of these permissions is missing.

### 4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

**AWS Lambda runs the code on AWS-managed compute resources.** There is no EC2 server or Lambda server that the user needs to start or stop. Lambda automatically creates an execution environment, runs the function when an S3 event is received, and removes or reuses the environment according to AWS behavior.

You pay for:

- The number of Lambda requests or invocations.
- Lambda execution time, measured in milliseconds and billed using allocated memory with a GB-second calculation.
- CloudWatch Logs ingestion and retained log storage, when applicable.
- S3 storage and selected requests or data transfer, if the account exceeds the included usage.

This lab can remain within AWS free-tier allowances if usage stays within the applicable limits.

---

## 9. Problems and How I Solved Them

### Problem 1 — The Lambda function was not invoked after upload

**Solution:** I opened the S3 bucket's **Properties** tab and verified that the `educative-lambda-function` trigger was configured for `s3:ObjectCreated:Put`. I also verified that the function was deployed in the same AWS Region.

### Problem 2 — The file was not organized into the correct folder

**Solution:** I verified that the uploaded filename included an extension. The function uses `os.path.splitext(s3_key)[1][1:].lower()` to obtain the extension, so `photo.PNG` produces the folder `png`.

### Problem 3 — The function could not copy or delete objects

**Solution:** I checked that Lambda was using `LabRole` and confirmed that the role allowed S3 access to the bucket. The role must permit listing the bucket and copying, reading, and deleting objects.

### Problem 4 — The file counts did not appear in CloudWatch

**Solution:** I opened the Lambda function's **Monitor** tab and selected **View logs in CloudWatch**. I then checked the latest log stream and verified that the test invocation had produced `START`, log-message, `END`, and `REPORT` entries.

---

## 10. Cleanup

To avoid unnecessary AWS charges and remove the lab resources:

1. Delete the test objects and extension folders from the S3 bucket.
2. Delete the S3 bucket.
3. Delete the `educative-lambda-function` Lambda function.
4. Remove the Lambda log group from CloudWatch Logs if no longer needed.
5. Verify that no other S3 event notifications remain configured.

The existing `LabRole` and AWS Academy learner environment resources should only be removed when allowed by the lab environment.

---

## 11. Conclusion

This lab demonstrated an event-driven serverless architecture using Amazon S3 and AWS Lambda. Uploading an object to S3 triggered the Lambda function through an S3 event notification. The function organized the object by file extension and provided processing information through Amazon CloudWatch Logs.

The exercise showed how AWS services can communicate without a continuously running application server. Amazon S3 handled storage and event generation, AWS Lambda performed the processing, and CloudWatch provided monitoring and execution logs.

---

**End of Lab 6 — Processing Amazon S3 Events Using AWS Lambda**