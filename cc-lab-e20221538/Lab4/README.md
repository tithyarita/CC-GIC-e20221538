# Cloud Lab 4 — Amazon VPC with Public and Private Subnets

## 1. Student Information

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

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

![VPC Creation](images/01-vpc.jpg)

### Task 2 — Create an Internet Gateway

Created an Internet Gateway named `lab4-internet-gateway` and attached it to `lab4-vpc`.

**Screenshot:**

![Internet Gateway](images/02-internet-gateway.jpg)

### Task 3 — Create a Public Subnet

Created `lab4-public-subnet` inside `lab4-vpc`.

- Availability Zone: `us-east-1a`
- IPv4 CIDR: `10.0.0.0/25`

**Screenshot:**

![Public Subnet](images/03-public-subnet.jpg)

### Task 4 — Configure the Public Route Table

Configured the public route table with a default route pointing to the Internet Gateway.

- Destination: `0.0.0.0/0`
- Target: `lab4-internet-gateway`

Associated the route table with `lab4-public-subnet`.

**Screenshot:**

![Public Route Table](images/04-public-route-table.jpg)

### Task 5 — Launch a Public EC2 Instance

Launched an EC2 instance named `lab4-ec2-01` in the public subnet.

Configuration:

- AMI: Amazon Linux 2
- Instance Type: `t2.micro`
- Storage: 8 GiB gp2
- Public IP: Enabled
- IAM Instance Profile: `LabInstanceProfile`

**Screenshot:**

![Public EC2 Instance](images/05-ec2-public.jpg)

### Task 6 — Test Public Internet Connectivity

Used AWS Systems Manager Run Command to execute:

```bash
sudo yum update -y
```

The command was executed on `lab4-ec2-01` to verify internet connectivity.

**Screenshot:**

![Public Internet Test](images/06-test-public.jpg)

### Task 7 — Create a Private Subnet

Created `lab4-private-subnet` inside `lab4-vpc`.

- Availability Zone: `us-east-1a`
- IPv4 CIDR: `10.0.0.128/25`

**Screenshot:**

![Private Subnet](images/07-private-subnet.jpg)

### Task 8 — Create a NAT Gateway

Created a public NAT Gateway named `lab4-nat-gateway` inside `lab4-public-subnet`.

Allocated an Elastic IP address for the NAT Gateway.

**Screenshot:**

![NAT Gateway](images/08-nat-gateway.jpg)

### Task 9 — Configure the Private Route Table

Created a route table named `lab4-custom-route-table` and associated it with `lab4-private-subnet`.

Configured the default route:

- Destination: `0.0.0.0/0`
- Target: `lab4-nat-gateway`

This allows resources in the private subnet to access the internet through the NAT Gateway.

**Screenshot:**

![Private Route Table](images/09-private-route-table.jpg)

### Task 10 — Launch a Private EC2 Instance

Launched an EC2 instance named `lab4-ec2-02` in `lab4-private-subnet`.

Configuration:

- AMI: Amazon Linux 2
- Instance Type: `t2.micro`
- Storage: 8 GiB gp2
- Public IP: Disabled
- IAM Instance Profile: `LabInstanceProfile`

**Screenshot:**

![Private EC2 Instance](images/10-ec2-private.jpg)

### Task 11 — Test Private Internet Connectivity

Used AWS Systems Manager Run Command to execute:

```bash
sudo yum update -y
```

The command was executed on `lab4-ec2-02` to verify that the private instance could access the internet through the NAT Gateway without having a public IP address.

**Screenshot:**

![Private Internet Test](images/11-test-private.jpg)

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

## 6. Questions and Answers

### 1. The VPC is `10.0.0.0/24` and the subnets are `10.0.0.0/25` and `10.0.0.128/25`. How many IP addresses does each block contain, and why do the two subnets not overlap?

The CIDR `/24` block contains `2^(32-24) = 2^8 = 256` IP addresses. It covers `10.0.0.0` through `10.0.0.255`.

Each `/25` subnet contains `2^(32-25) = 2^7 = 128` IP addresses:

| Block | Address range | Total addresses |
|---|---|---:|
| VPC `10.0.0.0/24` | `10.0.0.0`-`10.0.0.255` | 256 |
| Public subnet `10.0.0.0/25` | `10.0.0.0`-`10.0.0.127` | 128 |
| Private subnet `10.0.0.128/25` | `10.0.0.128`-`10.0.0.255` | 128 |

The two subnets do not overlap because they divide the VPC address space into two different halves. The public subnet owns the first 128 addresses, while the private subnet owns the final 128 addresses.

AWS reserves five IP addresses in every subnet for networking purposes. Therefore, each `/25` subnet has 123 usable addresses. The VPC block contains 256 total addresses, with five addresses reserved in each subnet for a combined 246 usable addresses across these two subnets.

### 2. Both subnets are in the same VPC. What exactly makes `lab4-public-subnet` public and `lab4-private-subnet` private?

Subnet names alone do not determine public or private behavior. The route tables and IP addressing determine the network behavior:

- `lab4-public-subnet` is associated with a route table containing `0.0.0.0/0 -> Internet Gateway`. An EC2 instance in this subnet can receive a public IP address and communicate with the internet through the Internet Gateway.
- `lab4-private-subnet` does not use a route directly to the Internet Gateway. Its default route is `0.0.0.0/0 -> NAT Gateway`. Instances have private IP addresses and can initiate outbound internet connections, but are not directly reachable from the internet.

Both subnets remain inside `10.0.0.0/24`, so they can communicate with one another through local VPC routing.

### 3. Why is the NAT gateway placed in the **public** subnet and not in the private one?

The NAT Gateway requires a route to the Internet Gateway and must have an Elastic IP address. The public subnet provides those properties:

1. The NAT Gateway is placed in `lab4-public-subnet`.
2. The public subnet route table sends `0.0.0.0/0` traffic to the Internet Gateway.
3. Resources in `lab4-private-subnet` send internet-bound traffic to the NAT Gateway.
4. The NAT Gateway replaces the private source IP address with its public Elastic IP address and forwards the traffic to the internet.

A NAT Gateway could not provide private-subnet internet access if it were placed behind a private route. It must have connectivity to a route that reaches the Internet Gateway.

### 4. `lab4-ec2-02` has no public IP address. Can someone on the internet open a connection to it? Can it download updates? Explain both answers.

Someone on the internet cannot directly open a connection to `lab4-ec2-02` because the instance has only a private IP address and no public IP or Elastic IP address. The Internet Gateway does not have a route to initiate a connection to the private subnet. Security groups may allow traffic, but they cannot compensate for a missing public route and public IP address.

The private instance can download updates because outbound traffic works in one direction. It sends traffic from its private IP address to the NAT Gateway. The NAT Gateway translates the address to its public Elastic IP address and forwards the request to the internet. Return traffic is tracked by NAT and sent back to the private instance.

The lab verified this behavior with `sudo yum update -y`.

### 5. You tested internet access with Systems Manager instead of SSH. Why did the instances need `LabInstanceProfile` for this?

AWS Systems Manager must communicate with the SSM Agent installed on each EC2 instance. The instance profile supplies temporary IAM credentials to the agent.

`LabInstanceProfile` allows the EC2 instances to call AWS Systems Manager APIs and communicate with the Systems Manager service. It does not provide public internet access by itself.

The required conditions were:

- An EC2 instance profile that grants the AWS-managed SSM permissions.
- The SSM Agent running on the instance.
- Network connectivity to Systems Manager endpoints.
- The instance registered and managed by AWS Systems Manager.

For `lab4-ec2-02`, network traffic to Systems Manager endpoints is enabled by the private subnet's NAT Gateway route. This avoids the need for SSH access or an inbound public IP address.

---

## 7. Problems and How I Solved Them

### Problem 1 — The public EC2 instance could not access the internet

**Solution:** I checked that `lab4-public-subnet` was associated with a route table containing `0.0.0.0/0 -> lab4-internet-gateway`. I also verified that the Internet Gateway was attached to `lab4-vpc` and that the instance had a public IP address.

### Problem 2 — The private EC2 instance could not download updates

**Solution:** I verified that `lab4-private-subnet` was associated with `lab4-custom-route-table`. I confirmed that the route table contained `0.0.0.0/0 -> lab4-nat-gateway`, the NAT Gateway was in the public subnet, and the NAT Gateway's Elastic IP address was active.

### Problem 3 — Systems Manager could not communicate with an instance

**Solution:** I checked that each EC2 instance used `LabInstanceProfile`, the SSM Agent was running, and the instance appeared in AWS Systems Manager Fleet Manager or Run Command. I also confirmed that the subnet routing allowed access to Systems Manager endpoints.

### Problem 4 — The private instance unexpectedly had a public IP address

**Solution:** I verified the private subnet's public-IP auto-assignment setting and launched `lab4-ec2-02` with public IPv4 assignment disabled. The private subnet should not assign public IP addresses to resources.

---

## 8. Conclusion

In this lab, I learned how to create and configure an Amazon VPC with public and private subnets. I also learned how to attach an Internet Gateway, configure route tables, and create a NAT Gateway.

I successfully demonstrated how a public EC2 instance can access the internet directly through an Internet Gateway, while a private EC2 instance can access the internet through a NAT Gateway without requiring a public IP address.

This lab helped me understand AWS networking, subnet isolation, routing, and basic cloud network security.

---

**End of Lab 4 — Amazon VPC with Public and Private Subnets**
