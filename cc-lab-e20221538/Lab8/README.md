Lab 8 - Getting Started with Cost Estimation

This lab estimates the AWS cost of a three-tier web application before it is deployed, using AWS Pricing Calculator. The application has an Application Load Balancer, an Amazon EC2 instance and an Amazon RDS for MySQL database.

Estimate date: 26 December 2026
Region: US West (Oregon)
Public estimate link: https://calculator.aws/#/estimate?id=838f125fa39f259161b231a4a53cc25d248acd8b
Exported CSV: my-estimate.csv
Estimate summary
Service	Description	Monthly (USD)	12 months (USD)	Share of total
Elastic Load Balancing	LoadBalancer	51.47	617.64	14.8%
Amazon EC2	EC2	32.19	386.28	9.3%
Amazon RDS for MySQL	Database	263.17	3,158.04	75.9%
Total		346.83	4,161.96	100%

The upfront cost is 0.00 USD. Taxes are not included. Prices can change, so an estimate made on another day may differ.

The database is the largest cost, at about three quarters of the total. For EC2, outbound data transfer (18.00 USD) costs more per month than the instances (11.86 USD).

Task 1 - Launch AWS Pricing Calculator

Opened https://calculator.aws/#/ and chose Create estimate. No AWS account is needed.

Task 2 - Add and configure services
Task 2.1 - Application Load Balancer
Setting	Value
Load balancer type	Application Load Balancer, in AWS Region
Number of load balancers	1
Processed bytes (EC2 targets)	0.36 GB per hour
New connections	100 per second
Average connection duration	3 minutes
Requests per second	400
Rule evaluations per request	20

![Load balancer configuration](images/02-load-balancer.png)

Task 2.2 - Amazon EC2
Setting	Value
Operating system	Linux
Workload	Daily spike traffic, Monday to Friday
Baseline / peak	1 instance / 2 instances
Peak duration	8 hours 30 minutes (default)
Instance type	t4g.small
Pricing	On-Demand
EBS storage	gp3, 30 GB, default IOPS and throughput
Data transfer in	Internet, 50 GB per month (free)
Data transfer out	Internet, 200 GB per month

![EC2 configuration](images/03-ec2.png)

Task 2.3 - Amazon RDS for MySQL
Setting	Value
Quantity	1
Instance type	db.m6g.large
Deployment option	Multi-AZ
Pricing model	OnDemand (default)
Storage	gp2, 100 GB
RDS Proxy	No
Backup Storage, Snapshot Export	Skipped
CloudWatch Database Insights	Yes (calculator default)

All three services added to the estimate:

![Services added](images/01-services-added.png)

Task 3 - Review and download the estimate

The summary shows the total and the cost of each service:

![Estimate summary](images/04-summary.png)

The estimate was exported with Export > CSV:

![CSV export](images/05-csv-export-dialog.png)

Task 4 - Save and share the estimate

The estimate was saved with Share, which created the public link above. The calculator says the link expires after 1 year.

![Share link](images/06-share-link.png)

Questions
1. Which service costs the most in your estimate? Give one reason from its configuration.

Amazon RDS for MySQL costs the most: 263.17 USD per month, about 76% of the total of 346.83 USD.

The main reason is the Multi-AZ deployment. AWS runs a second (standby) database instance with its own copy of the storage in another Availability Zone, so both the instance and the storage are paid for twice.

2. How does the RDS cost change with Single-AZ, and what do you lose?

I changed only the deployment option in the calculator and did not save it in the shared estimate.

Deployment	RDS cost per month	RDS cost for 12 months
Multi-AZ	263.17 USD	3,158.04 USD
Single-AZ	140.71 USD	1,688.52 USD
Saving	122.46 USD (about 47%)	1,469.52 USD

The instance and storage cost is cut in half. The total does not fall by exactly half because CloudWatch Database Insights (about 18.25 USD per month) costs the same in both cases.

With Single-AZ, I lose high availability. There is no standby copy in another Availability Zone and no automatic failover. If the instance or its Availability Zone fails, the application has no database until it is recovered or restored from a backup, and the most recent data may be lost. Maintenance can also cause longer downtime. Single-AZ is suitable for development and testing, and Multi-AZ is better for production.

3. Why is Daily spike traffic cheaper than running 2 instances all the time?

On-Demand instances are paid for only while they run. With Daily spike traffic, the second instance runs only during the peak (8 hours 30 minutes a day, Monday to Friday) instead of 24 hours a day.

Workload	Instance hours per month	Cost at 0.0168 USD per hour
2 instances all the time	1,460	24.53 USD
Daily spike traffic (1, peak 2)	706.1	11.86 USD

The spike workload costs about 52% less for the instances. The 706.1 hours count only the selected days, Monday to Friday. If the first instance also ran at weekends, the cost would be about 15.37 USD, which is still about 37% cheaper than 2 instances all the time.

4. Why is it useful to estimate the cost of an architecture before deploying it?
Avoid unexpected bills: the monthly and yearly cost is known before anything is created, so a budget can be planned and approved.
Find the expensive parts: this estimate shows that the database is about 76% of the total, so it is the first place to look for savings.
Compare options safely: choices such as Multi-AZ or Single-AZ can be compared without deploying or paying for them.
Choose the right size: instance types, storage and scaling can be matched to the expected traffic instead of paying for unused capacity.

An estimate is not the final bill. The real cost depends on actual usage and can change if AWS prices change.

Files
File	Content
README.md	This report
my-estimate.csv	Exported estimate
01-services-added.png	My Estimate with the three services
02-load-balancer.png	Load balancer configuration
03-ec2.png	EC2 configuration
04-summary.png	Total and cost of each service
05-csv-export.png	Export dialog and downloaded CSV file
06-share-link.png	Share dialog with the public link

02-load-balancer.png and 03-ec2.png are several scrolled captures joined into one image, because each form is taller than the screen.