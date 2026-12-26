# Cloud Lab 8 Submission — Cost Estimation

- **Student name:** Neth Tithyarita
- **Student ID:** e20221538
- **Date completed:** 26 December 2026
- **Public estimate link:** <https://calculator.aws/#/estimate?id=838f125fa39f259161b231a4a53cc25d248acd8b>
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

The estimate covers a three-tier web application in US West (Oregon): an Application Load Balancer, an Amazon EC2 instance and an Amazon RDS for MySQL database.

The RDS database was configured with these settings:

| Setting | Value |
|---|---|
| Quantity | 1 |
| Instance type | db.m6g.large |
| Deployment option | Multi-AZ |
| Pricing model | OnDemand |
| Storage | gp2, 100 GB |
| RDS Proxy | No |
| CloudWatch Database Insights | Yes (calculator default) |

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

| Setting | Value |
|---|---|
| Load balancer type | Application Load Balancer, in AWS Region |
| Number of load balancers | 1 |
| Processed bytes (EC2 targets) | 0.36 GB per hour |
| New connections | 100 per second |
| Average connection duration | 3 minutes |
| Requests per second | 400 |
| Rule evaluations per request | 20 |

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

| Setting | Value |
|---|---|
| Operating system | Linux |
| Workload | Daily spike traffic, Monday to Friday |
| Baseline / peak | 1 instance / 2 instances |
| Peak duration | 8 hours 30 minutes |
| Instance type | t4g.small |
| Pricing | On-Demand |
| EBS storage | gp3, 30 GB |
| Data transfer in | Internet, 50 GB per month (free) |
| Data transfer out | Internet, 200 GB per month |

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.28 |
| Amazon RDS for MySQL | 263.17 | 3,158.04 |
| **Total** | **346.83** | **4,161.96** |

The upfront cost is 0.00 USD, and taxes are not included.

## 5. CSV export

![CSV export](images/05-csv-export.png)

The estimate was exported with **Export > CSV** and saved as [estimate.csv](estimate.csv).

## 6. Shared link

![Share dialog](images/06-share-link.png)

The public link is at the top of this report. It expires after 1 year.

---

## Questions

### 1. Which service costs the most in your estimate? Give one reason from its configuration.

Amazon RDS for MySQL costs the most: 263.17 USD per month, about 76% of the total.

The main reason is the Multi-AZ deployment. AWS runs a standby database instance with its own copy of the storage in another Availability Zone, so both the instance and the storage are paid for twice.

### 2. How does the RDS cost change with Single-AZ, and what do you lose by choosing it?

| Deployment | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Multi-AZ | 263.17 | 3,158.04 |
| Single-AZ | 140.71 | 1,688.52 |
| **Saving** | **122.46 (about 47%)** | **1,469.52** |

The instance and storage cost is cut in half. The total falls by slightly less than half because CloudWatch Database Insights (about 18.25 USD per month) costs the same in both cases. I did not save this change in the shared estimate.

With Single-AZ, I lose high availability. There is no standby in another Availability Zone and no automatic failover. If the instance or its Availability Zone fails, the application has no database until it is recovered or restored from a backup, and recent data may be lost. Single-AZ is suitable for development and testing, while Multi-AZ is better for production.

### 3. Why is Daily spike traffic cheaper than running 2 instances all the time?

On-Demand instances are paid for only while they run. With Daily spike traffic, the second instance runs only during the peak (8 hours 30 minutes a day, Monday to Friday) instead of 24 hours a day.

| Workload | Instance hours per month | Monthly cost (USD) |
|---|---:|---:|
| 2 instances all the time | 1,460 | 24.53 |
| Daily spike traffic (1 instance, 2 at peak) | 706.1 | 11.86 |

The spike workload costs about 52% less. The calculator counts only the selected days, Monday to Friday. If the first instance also ran at weekends, the cost would be about 15.37 USD, which is still about 37% cheaper.

### 4. Why is it useful to estimate the cost of an architecture before deploying it?

- **Avoid unexpected bills:** the monthly and yearly cost is known before anything is created, so a budget can be planned.
- **Find the expensive parts:** here the database is about 76% of the total, so it is the first place to look for savings.
- **Compare options safely:** choices such as Multi-AZ or Single-AZ can be compared without deploying or paying for them.
- **Choose the right size:** instance types, storage and scaling can be matched to the expected traffic.

An estimate is not the final bill. The real cost depends on actual usage and current AWS prices.
