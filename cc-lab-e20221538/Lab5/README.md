# Cloud Lab 5 — AWS Database Options

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

---

## 1. Overview

This lab explores AWS database and storage services and demonstrates how to deploy a web application that uses cloud infrastructure. The environment includes an EC2 instance, an S3 bucket, an Amazon RDS SQL database, an Amazon Aurora database, and an Amazon DynamoDB table.

The final application is a small social media website that allows a user to sign up, sign in, and view or create posts.

---

## 2. Lab Objectives

- Create a security group for database and application access.
- Launch an EC2 instance to host the web application.
- Create an Amazon S3 bucket for application or image storage.
- Create an Amazon RDS MySQL database instance.
- Create an Amazon Aurora MySQL database cluster.
- Create an Amazon DynamoDB table.
- Start and test the deployed social media application.
- Compare the available database options.
- Verify the complete AWS infrastructure.
- Clean up the AWS resources after completing the lab.

---

## 3. AWS Architecture

| AWS Resource | Configuration / Purpose |
|---|---|
| EC2 instance | `aws-database-options-lab-instance` — hosts and runs the web application |
| Security group | `aws-database-options-security-group` — controls inbound application and database access |
| S3 bucket | `clab-imagestore-rita-2026` — object storage |
| Amazon RDS | `aws-dbo-sql` — MySQL Community database |
| RDS class | `db.t4g.small` |
| Aurora cluster | `aws-dbo-aurora` — Aurora MySQL database |
| Aurora instance | `aws-dbo-aurora-instance-1` — writer instance |
| Database name | `educative_db` |
| Aurora master username | `admin` |
| DynamoDB table | `posts` — partition key `post_id (S)` |
| Application | Social Media Application — sign-in, sign-up, and post management |

---

## 4. Lab Implementation

### Task 1 — Create the Security Group

Created a security group named `aws-database-options-security-group` for the database options environment.

The security group has inbound TCP rules for the application and database services, including:

- SSH: TCP port `22`
- Application port: TCP port `8000`
- Database port: TCP port `5173`

The security group was associated with the EC2 instance.

**Screenshot:**

![Database options security group](images/01-security-group.png)

### Task 2 — Launch the EC2 Application Instance

Launched an EC2 instance named `aws-database-options-lab-instance`.

The instance configuration includes:

- Instance type: `t2.micro`
- Instance state: Running
- Availability Zone: `us-east-1d`
- Public IPv4 DNS: Assigned
- Security group: `aws-database-options-security-group`

EC2 was used to host and run the web application.

**Screenshot:**

![EC2 running instance](images/02-ec2-running.png)

### Task 3 — Create the Amazon S3 Bucket

Created an Amazon S3 bucket named `clab-imagestore-rita-2026`.

The bucket uses Block Public Access to prevent public access. S3 provides highly scalable object storage for files such as images or application assets.

**Screenshot:**

![S3 bucket configuration](images/03-s3-bucket.png)

### Task 4 — Create the Amazon RDS SQL Database

Created an Amazon RDS database with the identifier `aws-dbo-sql`.

Configuration observed in the console:

- Engine: MySQL Community
- Role: Instance
- Class: `db.t4g.small`
- Status: Available
- Region and Availability Zone: `us-east-1`
- Internet access: Disabled
- IAM database authentication: Disabled

RDS is suitable for applications that use a managed relational SQL database.

**Screenshot:**

![Amazon RDS SQL database](images/04-rds-sql.png)

### Task 5 — Create the Amazon Aurora Database

Created an Amazon Aurora database cluster named `aws-dbo-aurora`.

The cluster contains:

- Database identifier: `aws-dbo-aurora`
- Instance: `aws-dbo-aurora-instance-1`
- Engine: Aurora MySQL
- Database name: `educative_db`
- Master username: `admin`
- Port: `3306`
- Status: Available
- Region: `us-east-1`

Aurora provides a managed MySQL-compatible database cluster with high availability and replication features.

**Screenshot:**

![Amazon Aurora cluster](images/05-aurora-cluster.png)

### Task 6 — Create the DynamoDB Table

Created a DynamoDB table named `posts`.

The table configuration includes:

- Table status: Active
- Partition key: `post_id` (String)
- Sort key: Not configured
- Read capacity mode: On-demand
- Deletion protection: Off
- Replication regions: None

DynamoDB provides serverless NoSQL storage for application records that can be identified by a partition key.

**Screenshot:**

![DynamoDB posts table](images/06-dynamodb-table.png)

### Task 7 — Run and Test the Application

Started the social media application on the EC2 instance and verified that it was reachable through HTTP.

The application provides:

- A sign-in page.
- A sign-up link for new users.
- A main feed with a **Create a Post** button.
- A list of posts created by signed-in users.

The application displayed posts in the format:

- Post title
- Post content
- User who created the post

**Application sign-in page:**

![Social media application sign-in page](images/08-app-browser.png)

**Application post feed:**

![Social media application post feed](images/10-signup-post.png)

### Task 8 — Verify the Final Infrastructure

Verified the final environment from the AWS consoles. The infrastructure includes the EC2 instance, security group, S3 bucket, RDS database, Aurora cluster, and DynamoDB table.

**Screenshot:**

![Final AWS database infrastructure](images/09-final-infrastructure.png)

---

## 5. Database and Storage Comparison

| Service | Type | Typical Use |
|---|---|---|
| Amazon RDS | Managed relational SQL database | Applications that require MySQL, PostgreSQL, SQL Server, Oracle, or MariaDB |
| Amazon Aurora | Managed relational database compatible with MySQL or PostgreSQL | High-performance relational workloads and clustered database requirements |
| Amazon DynamoDB | Managed NoSQL key-value and document database | Serverless applications requiring low-latency reads and writes |
| Amazon S3 | Object storage | Images, backups, static files, logs, and application assets |
| Amazon EC2 | Virtual server | Hosting application code and required services |

---

## 6. Results and Verification

The lab demonstrated the following results:

- The EC2 instance ran the social media application successfully.
- The security group allowed the required SSH, application, and database network traffic.
- The S3 bucket was available for storing object data with public access blocked.
- Amazon RDS and Amazon Aurora provided relational database options.
- DynamoDB stored social media posts using the `post_id` partition key.
- The application sign-in and post feed pages were accessible.

---

## 7. Cleanup

After capturing all required screenshots, the following resources should be removed to avoid unnecessary AWS charges:

1. Terminate the EC2 application instance.
2. Delete the DynamoDB `posts` table.
3. Delete the Aurora cluster and its database instance.
4. Delete the Amazon RDS database instance.
5. Empty and delete the S3 bucket.
6. Delete the database and application security group.
7. Verify that no Elastic IP addresses or other related resources remain.

---

## 8. Conclusion

In this lab, I configured and compared several AWS database and storage services. I launched an EC2 instance, created an S3 bucket, deployed an RDS MySQL database, created an Aurora MySQL cluster, and added a DynamoDB table.

The experiment demonstrated the difference between relational, distributed relational, and NoSQL database services. Amazon RDS and Aurora are suitable for structured relational data, while DynamoDB is suitable for serverless key-based application data. Amazon S3 provides durable object storage, and EC2 provides the compute environment needed to run a web application.

---

**End of Lab 5 — AWS Database Options**