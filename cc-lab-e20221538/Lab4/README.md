# Cloud Lab 4 — Amazon VPC with Public and Private Subnets

## 1. Student Information

| Item | Details |
|---|---|
| Student Name | Neth Tithyarita |
| Student ID | e20221538 |
| Course | Cloud Computing |
| Lab | Lab 4 – Amazon VPC |
| AWS Region | US East (N. Virginia) – `us-east-1` |
| AWS Environment | AWS Academy Learner Lab |

---

## 2. Lab Objectives

The objectives of this lab are:

1. Create an Amazon Virtual Private Cloud (VPC).
2. Create and attach an Internet Gateway to the VPC.
3. Create public and private subnets.
4. Configure route tables to control network traffic.
5. Launch an EC2 instance in the public subnet.
6. Test internet connectivity using AWS Systems Manager (SSM).
7. Create a NAT Gateway to provide internet access to the private subnet.
8. Launch an EC2 instance in the private subnet without a public IP address.
9. Verify internet connectivity from the private instance.
10. Clean up all AWS resources after completing the lab.

---

## 3. AWS Network Architecture

This lab implements a VPC containing two subnets:

- **Public Subnet:** Contains an EC2 instance with a public IP address. It accesses the internet through an Internet Gateway.
- **Private Subnet:** Contains an EC2 instance without a public IP address. It accesses the internet through a NAT Gateway located in the public subnet.

### Network Configuration

| Resource | Name | Configuration |
|---|---|---|
| VPC | `lab4-vpc` | `10.0.0.0/24` |
| Internet Gateway | `lab4-internet-gateway` | Attached to VPC |
| Public Subnet | `lab4-public-subnet` | `10.0.0.0/25` |
| Private Subnet | `lab4-private-subnet` | `10.0.0.128/25` |
| NAT Gateway | `lab4-nat-gateway` | Public NAT Gateway |
| Public Route Table | Main route table | Internet Gateway |
| Private Route Table | `lab4-custom-route-table` | NAT Gateway |
| Public EC2 | `lab4-ec2-01` | Public IP enabled |
| Private EC2 | `lab4-ec2-02` | Public IP disabled |

### Routing Configuration

**Public Route Table**

| Destination | Target |
|---|---|
| `10.0.0.0/24` | local |
| `0.0.0.0/0` | Internet Gateway |

**Private Route Table**

| Destination | Target |
|---|---|
| `10.0.0.0/24` | local |
| `0.0.0.0/0` | NAT Gateway |

---

## 4. Lab Implementation

### Task 1 — Create a VPC

Created a VPC named `lab4-vpc` with the IPv4 CIDR block `10.0.0.0/24`.

**Screenshot:**

![VPC Creation](images/01-vpc.png)

### Task 2 — Create an Internet Gateway

Created an Internet Gateway named `lab4-internet-gateway` and attached it to `lab4-vpc`.

**Screenshot:**

![Internet Gateway](images/02-internet-gateway.png)

### Task 3 — Create a Public Subnet

Created `lab4-public-subnet` inside `lab4-vpc`.

- Availability Zone: `us-east-1a`
- IPv4 CIDR: `10.0.0.0/25`

**Screenshot:**

![Public Subnet](images/03-public-subnet.png)

### Task 4 — Configure the Public Route Table

Configured the public route table with a default route pointing to the Internet Gateway.

- Destination: `0.0.0.0/0`
- Target: `lab4-internet-gateway`

Associated the route table with `lab4-public-subnet`.

**Screenshot:**

![Public Route Table](images/04-public-route-table.png)

### Task 5 — Launch a Public EC2 Instance

Launched an EC2 instance named `lab4-ec2-01` in the public subnet.

Configuration:

- AMI: Amazon Linux 2
- Instance Type: `t2.micro`
- Storage: 8 GiB gp2
- Public IP: Enabled
- IAM Instance Profile: `LabInstanceProfile`

**Screenshot:**

![Public EC2 Instance](images/05-ec2-public.png)

### Task 6 — Test Public Internet Connectivity

Used AWS Systems Manager Run Command to execute:

```bash
sudo yum update -y
```

The command was executed on `lab4-ec2-01` to verify internet connectivity.

**Screenshot:**

![Public Internet Test](images/06-test-public.png)

### Task 7 — Create a Private Subnet

Created `lab4-private-subnet` inside `lab4-vpc`.

- Availability Zone: `us-east-1a`
- IPv4 CIDR: `10.0.0.128/25`

**Screenshot:**

![Private Subnet](images/07-private-subnet.png)

### Task 8 — Create a NAT Gateway

Created a public NAT Gateway named `lab4-nat-gateway` inside `lab4-public-subnet`.

Allocated an Elastic IP address for the NAT Gateway.

**Screenshot:**

![NAT Gateway](images/08-nat-gateway.png)

### Task 9 — Configure the Private Route Table

Created a route table named `lab4-custom-route-table` and associated it with `lab4-private-subnet`.

Configured the default route:

- Destination: `0.0.0.0/0`
- Target: `lab4-nat-gateway`

This allows resources in the private subnet to access the internet through the NAT Gateway.

**Screenshot:**

![Private Route Table](images/09-private-route-table.png)

### Task 10 — Launch a Private EC2 Instance

Launched an EC2 instance named `lab4-ec2-02` in `lab4-private-subnet`.

Configuration:

- AMI: Amazon Linux 2
- Instance Type: `t2.micro`
- Storage: 8 GiB gp2
- Public IP: Disabled
- IAM Instance Profile: `LabInstanceProfile`

**Screenshot:**

![Private EC2 Instance](images/10-ec2-private.png)

### Task 11 — Test Private Internet Connectivity

Used AWS Systems Manager Run Command to execute:

```bash
sudo yum update -y
```

The command was executed on `lab4-ec2-02` to verify that the private instance could access the internet through the NAT Gateway without having a public IP address.

**Screenshot:**

![Private Internet Test](images/11-test-private.png)

### Task 12 — Clean Up AWS Resources

After completing the lab and capturing all required screenshots, the following resources were cleaned up:

1. Terminated both EC2 instances.
2. Removed the default internet routes from the route tables.
3. Deleted the NAT Gateway.
4. Released the allocated Elastic IP address.
5. Detached and deleted the Internet Gateway.
6. Deleted the VPC and its associated resources.

This cleanup prevents unnecessary AWS charges.

---

## 5. Results and Verification

The lab demonstrates the difference between public and private subnets.

| Test | Expected Result |
|---|---|
| Public EC2 internet access | Success |
| Public EC2 public IP | Available |
| Private EC2 internet access | Success through NAT Gateway |
| Private EC2 public IP | Not assigned |
| Public subnet routing | Internet Gateway |
| Private subnet routing | NAT Gateway |

Both EC2 instances use AWS Systems Manager to execute commands and verify internet connectivity.

---

## 6. Conclusion

In this lab, I learned how to create and configure an Amazon VPC with public and private subnets. I also learned how to attach an Internet Gateway, configure route tables, and create a NAT Gateway.

I successfully demonstrated how a public EC2 instance can access the internet directly through an Internet Gateway, while a private EC2 instance can access the internet through a NAT Gateway without requiring a public IP address.

This lab helped me understand AWS networking, subnet isolation, routing, and basic cloud network security.

---

**End of Lab 4 — Amazon VPC with Public and Private Subnets**
