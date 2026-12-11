# Cloud Lab 5 — AWS Database Options

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

---

## 1. Overview

This lab explores different AWS database and storage services and demonstrates how to deploy a web application using cloud infrastructure.

The infrastructure consists of Amazon EC2, Amazon S3, Amazon RDS, Amazon Aurora, and Amazon DynamoDB.

The final application is a simple social media website that allows users to register, sign in, create posts, and view posts published by users.

Through this lab, I gained practical experience configuring AWS resources, connecting databases to a web application, and understanding the differences between relational and NoSQL database services.

---

## 2. Lab Objectives

The main objectives of this lab are:

- Create and configure a security group for application access.
- Launch an EC2 instance to host the web application.
- Create an Amazon S3 bucket for object storage.
- Create an Amazon RDS MySQL database.
- Create an Amazon Aurora MySQL database cluster.
- Create an Amazon DynamoDB table.
- Deploy and test the social media application.
- Understand the differences between AWS database services.
- Verify the AWS infrastructure.
- Clean up AWS resources after completing the lab.

---

## 3. AWS Architecture

The following table summarizes the AWS resources created during this lab.

| AWS Resource | Configuration / Purpose |
|---|---|
| EC2 instance | `aws-database-options-lab-instance` — hosts the web application |
| Security group | `aws-database-options-security-group` — controls network access |
| S3 bucket | `clab-imagestore-rita-2026` — stores objects and application files |
| Amazon RDS | `aws-dbo-sql` — MySQL relational database |
| RDS instance class | `db.t4g.small` |
| Aurora cluster | `aws-dbo-aurora` — Aurora MySQL database |
| Aurora instance | `aws-dbo-aurora-instance-1` — writer instance |
| Database name | `educative_db` |
| Aurora master username | `admin` |
| DynamoDB table | `posts` — stores post information |
| Partition key | `post_id` (String) |
| Application | Social Media Application — user authentication and post management |

The application uses different database services for different purposes. Amazon RDS and Aurora provide relational database capabilities, while DynamoDB provides NoSQL storage.

---

## 4. Lab Implementation

### Task 1 — Create the Security Group

I created a security group named `aws-database-options-security-group` to control inbound network traffic to the application environment.

The security group was configured with the following inbound rules:

- SSH: TCP port `22`
- Backend application: TCP port `8000`
- Frontend application: TCP port `5173`

The security group was associated with the EC2 instance to allow the required network connections.

**Screenshot:**

![Database options security group](images/01-security-group.png)

### Task 2 — Launch the EC2 Application Instance

I launched an EC2 instance named `aws-database-options-lab-instance`.

The instance configuration was:

- Instance type: `t2.micro`
- Instance state: Running
- Availability Zone: `us-east-1d`
- Public IPv4 DNS: Assigned
- Security group: `aws-database-options-security-group`

The EC2 instance provides the computing environment for running the social media application.

**Screenshot:**

![EC2 running instance](images/02-ec2-running.png)

### Task 3 — Create the Amazon S3 Bucket

I created an Amazon S3 bucket named `clab-imagestore-rita-2026`.

Amazon S3 is an object storage service that can store files such as images, documents, backups, and application assets.

The bucket configuration included Block Public Access to prevent unauthorized public access to its objects.

**Screenshot:**

![S3 bucket configuration](images/03-s3-bucket.png)

### Task 4 — Create the Amazon RDS SQL Database

I created an Amazon RDS database with the identifier `aws-dbo-sql`.

The database configuration was:

- Database engine: MySQL Community
- Database role: Instance
- Instance class: `db.t4g.small`
- Status: Available
- Region: `us-east-1`
- Internet access: Disabled
- IAM database authentication: Disabled

Amazon RDS provides a managed relational database service. It reduces the need to manage database infrastructure manually and supports structured data using SQL.

**Screenshot:**

![Amazon RDS SQL database](images/04-rds-sql.png)

### Task 5 — Create the Amazon Aurora Database

I created an Amazon Aurora database cluster named `aws-dbo-aurora`.

The configuration included:

- Database identifier: `aws-dbo-aurora`
- Instance identifier: `aws-dbo-aurora-instance-1`
- Database engine: Aurora MySQL
- Database name: `educative_db`
- Master username: `admin`
- Database port: `3306`
- Status: Available
- Region: `us-east-1`

The cluster contains a writer instance that handles database write operations.

Amazon Aurora is a managed relational database compatible with MySQL and PostgreSQL. It provides high performance, scalability, and database replication capabilities.

**Screenshot:**

![Amazon Aurora cluster](images/05-aurora-cluster.png)

### Task 6 — Create the DynamoDB Table

I created an Amazon DynamoDB table named `posts`.

The table configuration included:

- Table name: `posts`
- Partition key: `post_id`
- Key type: String
- Sort key: Not configured
- Read capacity mode: On-demand
- Deletion protection: Off
- Replication regions: None
- Table status: Active

DynamoDB is a fully managed NoSQL database service. It stores data as items and allows applications to retrieve records using their primary keys.

In this application, DynamoDB is used to store social media post content.

**Screenshot:**

![DynamoDB posts table](images/06-dynamodb-table.png)

### Task 7 — Run and Test the Application

After configuring the AWS resources, I started the social media application on the EC2 instance.

I accessed the application through its HTTP address and verified that the main features were working.

The application provides the following features:

- User sign-in.
- User registration.
- Main post feed.
- Create a Post functionality.
- Display posts created by users.
- Show post titles, content, and usernames.

I tested the application by accessing the sign-in page and checking the post feed.

**Application sign-in page:**

![Social media application sign-in page](images/08-app-browser.png)

**Application post feed:**

![Social media application post feed](images/10-signup-post.png)

### Task 8 — Verify the Final Infrastructure

After completing the implementation, I checked the AWS Management Console to verify that the required resources had been created successfully.

The final infrastructure included:

- One EC2 application instance.
- One security group.
- One Amazon S3 bucket.
- One Amazon RDS MySQL database.
- One Amazon Aurora MySQL cluster.
- One DynamoDB table.

The resources were available in the AWS Management Console and the application was accessible through the browser.

**Screenshot:**

![Final AWS database infrastructure](images/09-final-infrastructure.png)

---

## 5. Database and Storage Comparison

During this lab, I worked with several AWS services. Each service provides different capabilities and is suitable for different application requirements.

| AWS Service | Database / Storage Type | Main Purpose |
|---|---|---|
| Amazon RDS | Relational SQL database | Stores structured data using SQL |
| Amazon Aurora | Relational database | Provides high-performance MySQL- or PostgreSQL-compatible database services |
| Amazon DynamoDB | NoSQL database | Stores key-value and document data |
| Amazon S3 | Object storage | Stores images, documents, backups, and files |
| Amazon EC2 | Virtual server | Runs and hosts application code |

**Explanation:**

- **Amazon RDS:** Suitable for applications that require relational tables, SQL queries, and structured relationships.
- **Amazon Aurora:** Suitable for applications that require high database performance, scalability, and replication.
- **Amazon DynamoDB:** Suitable for applications that require flexible data structures and fast key-based access.
- **Amazon S3:** Suitable for storing files and other unstructured objects.
- **Amazon EC2:** Provides computing resources to run the application and connect to other AWS services.

---

## 6. Lab Questions and Answers

### Question 1

**Signup writes to the Aurora writer endpoint and login reads from the reader endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?**

**Answer:**

When an Aurora cluster has no Aurora Replica, the reader endpoint directs read requests to the available primary writer instance.

Therefore, the same Aurora instance handles both write and read operations.

The application still works because the writer instance supports both reading and writing data. User registration can write information through the writer endpoint, while login can retrieve user information through the reader endpoint.

### Question 2

**A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?**

**Answer:**

The two databases store different parts of the post information.

- **RDS (`user_post` table):** Stores relational information about posts, such as the post ID and the username associated with each post.
- **DynamoDB (`posts` table):** Stores the actual post information, such as the post title and content, using `post_id` as the partition key.

The `/get_posts` endpoint retrieves the relational records from the RDS `user_post` table and uses each `post_id` to retrieve the corresponding post item from DynamoDB.

The application then combines the information from both databases into a complete post record for display in the social media feed.

This process is an application-level join because the information comes from two different database services.

### Question 3

**The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?**

**Answer:**

If the same user publishes two posts within the same second, both posts will generate the same post ID because the ID contains only the username and time down to seconds.

Similarly, if the user publishes another post on a different day at exactly the same time, the generated ID will also be identical because the date is not included.

Since DynamoDB uses `post_id` as its partition key, the second write with the same key can overwrite the existing item rather than create a separate post.

To prevent this problem, the application should generate a unique post ID by including a full timestamp, milliseconds, or a UUID (Universally Unique Identifier).

### Question 4

**Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?**

**Answer:**

The lab uses DynamoDB to store post content because it is a NoSQL database designed for flexible data structures and scalable data access.

Social media posts can contain different types of information, and their content may change as application requirements grow.

DynamoDB allows the application to store and retrieve post items using their unique partition keys without requiring a traditional relational table structure.

Meanwhile, RDS is used to store relational information, such as the relationship between usernames and post IDs.

This design demonstrates how an application can use both SQL and NoSQL databases according to their different strengths.

### Question 5

**The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.**

**Answer:**

There are two major security risks:

**1. Storing passwords in plain text**

If an attacker gains access to the users table, they can directly read users' passwords because the passwords are not encrypted or hashed.

This could expose users' accounts and potentially allow attackers to access other services if users reuse the same password.

The application should store passwords using a secure password-hashing algorithm, such as Argon2id or bcrypt, instead of storing plain-text passwords.

**2. Allowing public access to S3 objects**

If the S3 bucket allows anyone to read its objects, sensitive files may be exposed to unauthorized users.

For example, private documents, personal images, or confidential application files could be accessed by anyone who knows or discovers the object URL.

The bucket should use appropriate access controls, such as Block Public Access and IAM policies, to restrict access to authorized users.

---

## 7. Results and Verification

After completing the lab, I successfully demonstrated the use of different AWS database and storage services.

The main results were:

- The EC2 instance was launched and used to host the social media application.
- The security group was configured to allow the required network traffic.
- The S3 bucket was created for object storage.
- Amazon RDS was configured as a relational SQL database.
- Amazon Aurora was created as a MySQL-compatible database cluster.
- DynamoDB was configured to store post information using the `post_id` partition key.
- The social media application provided user registration, sign-in, and post management features.
- The application was accessible through a web browser.

This lab also demonstrated how one application can use multiple database services to manage different types of information.

---

## 8. Cleanup

After completing the lab and capturing all required screenshots, I needed to remove the AWS resources to prevent unnecessary charges.

The cleanup procedure includes:

1. Terminate the EC2 application instance.
2. Delete the DynamoDB `posts` table.
3. Delete the Aurora database instance and cluster.
4. Delete the Amazon RDS database instance.
5. Empty the S3 bucket and delete it.
6. Delete the security group after ensuring that no resources depend on it.
7. Check for remaining Elastic IP addresses and other billable resources.
8. Verify that all lab resources have been removed successfully.

**Note:** Before deleting the resources, I ensured that the required screenshots and project files had been saved.

---

## 9. Conclusion

In conclusion, this lab provided practical experience with AWS database and storage services. I successfully created and configured an EC2 instance, an S3 bucket, an Amazon RDS MySQL database, an Amazon Aurora cluster, and an Amazon DynamoDB table.

I also deployed and tested a social media application that supports user registration, authentication, and post management.

One of the most important things I learned from this lab is that different database services can work together in one application. RDS and Aurora are suitable for relational data, while DynamoDB provides flexible NoSQL storage. Amazon S3 stores objects and files, while EC2 provides the computing environment for running the application.

Furthermore, the lab helped me understand database endpoints, application-level data integration, primary keys, database security, and the importance of protecting user information.

Overall, this lab improved my practical understanding of AWS cloud infrastructure and how different database services can be integrated to build a web application.

---

**End of Cloud Lab 5 — AWS Database Options**