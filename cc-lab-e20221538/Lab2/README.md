# Lab 2: Attach an Application Load Balancer to an EC2 Auto Scaling Group

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

## 1. Overview

This lab demonstrates how to configure an **Application Load Balancer (ALB)** with an **EC2 Auto Scaling Group (ASG)** on Amazon Web Services (AWS).

The purpose is to distribute incoming web traffic across multiple EC2 instances and maintain application availability by automatically replacing unhealthy instances.

## 2. Objectives

- Create security groups for the Application Load Balancer and EC2 instances.
- Create a Target Group and configure health checks.
- Create an internet-facing Application Load Balancer.
- Configure an EC2 Launch Template.
- Create an Auto Scaling Group with multiple EC2 instances.
- Attach the Target Group to the Auto Scaling Group.
- Test load balancing using the ALB DNS name.
- Simulate an application failure and observe automatic instance replacement.

## 3. AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Provides virtual servers to host the web application. |
| Security Groups | Control inbound and outbound network traffic. |
| Application Load Balancer | Distributes incoming HTTP requests across EC2 instances. |
| Target Group | Registers EC2 instances and monitors their health. |
| Launch Template | Defines the configuration for launching EC2 instances. |
| Auto Scaling Group | Maintains the required number of EC2 instances and replaces unhealthy instances. |

## 4. Implementation Steps

### Step 1: Create Security Groups

Two security groups were created:

**LoadBalancerSecurityGroup**
- Allows inbound HTTP traffic on port 80.
- Source: Anywhere IPv4 (`0.0.0.0/0`).

**LaunchTemplateSecurityGroup**
- Allows inbound HTTP traffic on port 80.
- Allows inbound SSH traffic on port 22.
- Source: Anywhere IPv4 (`0.0.0.0/0`).

These security groups control access to the load balancer and EC2 instances.

**Screenshot:**

![Load Balancer Security Group](images/01-sg-load-balancer.jpg)

![Launch Template Security Group](images/02-sg-launch-template.jpg)

### Step 2: Create a Target Group

Created a target group with the following configuration:

- Target group name: `LoadBalancerTargetGroup`
- Target type: Instances
- Protocol: HTTP
- Port: 80
- Health check protocol: HTTP
- Health check path: `/`
- Success code: `200`
- Health check interval: 30 seconds

The target group receives traffic from the load balancer and checks whether the registered EC2 instances are healthy.

**Screenshot:**

![Target Group](images/03-target-group.jpg)

![Target Group Health Checks](images/04-health-checks.jpg)

### Step 3: Create an Application Load Balancer

Created an internet-facing Application Load Balancer.

Configuration:
- Name: `MyLoadBalancer`
- Scheme: Internet-facing
- IP address type: IPv4
- Listener: HTTP (Port 80)
- Security group: `LoadBalancerSecurityGroup`
- Default action: Forward requests to `LoadBalancerTargetGroup`

The ALB distributes incoming HTTP requests to healthy EC2 instances.

**Screenshot:**

![Application Load Balancer List](images/05-load-balancer-list.jpg)

![Application Load Balancer Details](images/06-load-balancer-details.jpg)

### Step 4: Create a Launch Template

Created a launch template named `AutoScalingLaunchTemplate`.

Configuration:
- AMI: Amazon Linux 2023
- Instance type: `t2.micro`
- Security group: `LaunchTemplateSecurityGroup`

The following User Data script installs and starts the Apache web server and creates a simple HTML page:

```bash
#!/bin/bash
# Enabling admin rights
sudo su

# Updating system and installing httpd
yum update -y
yum install -y httpd.x86_64

# Launching a simple httpd server
systemctl start httpd.service
systemctl enable httpd.service

# Writing HTML file to serve on the httpd server
echo "Hello World from ($(hostname))" > /var/www/html/index.html
```

Each EC2 instance displays its own hostname when the web page is accessed.

**Screenshot:**

![Auto Scaling Launch Template](images/07-launch-template.jpg)

### Step 5: Create an Auto Scaling Group

Created an Auto Scaling Group named `MyAutoScalingGroup`.

Configuration:
- Launch template: `AutoScalingLaunchTemplate`
- Minimum capacity: 2
- Desired capacity: 2
- Maximum capacity: 3
- Network: Default VPC
- Subnets: All available Availability Zones
- Target group: `LoadBalancerTargetGroup`
- Health check type: ELB

The Auto Scaling Group maintains at least two EC2 instances and can launch additional instances when required.

**Screenshot:**

![Auto Scaling Group List](images/08-asg-list.jpg)

![Auto Scaling Group Details](images/09-asg-details.jpg)

### Step 6: Test the Application Load Balancer

After the EC2 instances were launched and registered with the target group:

1. Waited for the target health status to become Healthy.
2. Copied the DNS name of `MyLoadBalancer`.
3. Opened the DNS name in a web browser.
4. Refreshed the page several times.

The web page displays:

`Hello World from (hostname)`

Different hostnames demonstrate that requests are being distributed across different EC2 instances.

**Screenshot:**

![Load Balancer Browser Test 1](images/10-browser-1.jpg)

![Load Balancer Browser Test 2](images/11-browser-2.jpg)

### Step 7: Test Automatic Instance Replacement

To test the Auto Scaling Group's recovery capability:

1. Connected to one EC2 instance using EC2 Instance Connect.
2. Stopped the Apache web server using:

```bash
sudo systemctl stop httpd.service
```

3. Checked the Target Group to observe the unhealthy instance.
4. Observed the Auto Scaling Group launch a replacement instance.
5. Waited for the replacement instance to become healthy.

This demonstrates how Auto Scaling helps maintain application availability when an instance becomes unhealthy.

**Screenshot:**

![Stopping Apache HTTP Server](images/12-stop-httpd.jpg)

![Unhealthy Target](images/13-target-unhealthy.jpg)

![Replaced Target](images/14-target-replaced.jpg)

## 5. Screenshots

The `images` folder contains screenshots documenting the lab implementation.

| No. | Screenshot | Description |
|---|---|---|
| 01 | `01-sg-load-balancer.jpg` | Load Balancer Security Group |
| 02 | `02-sg-launch-template.jpg` | Launch Template Security Group |
| 03 | `03-target-group.jpg` | Target Group configuration |
| 04 | `04-health-checks.jpg` | Target Group health check settings |
| 05 | `05-load-balancer-list.jpg` | Load Balancer list |
| 06 | `06-load-balancer-details.jpg` | Load Balancer details |
| 07 | `07-launch-template.jpg` | Launch Template configuration |
| 08 | `08-asg-list.jpg` | Auto Scaling Group list |
| 09 | `09-asg-details.jpg` | Auto Scaling Group details |
| 10 | `10-browser-1.jpg` | First browser test |
| 11 | `11-browser-2.jpg` | Second browser test |
| 12 | `12-stop-httpd.jpg` | Stopping Apache web server |
| 13 | `13-target-unhealthy.jpg` | Unhealthy target status |
| 14 | `14-target-replaced.jpg` | Replacement instance health status |

## 6. Expected Results

After completing the lab:

- The Application Load Balancer receives HTTP requests from users.
- Incoming requests are forwarded to healthy EC2 instances.
- The Target Group monitors the health of registered instances.
- The Auto Scaling Group maintains the desired number of instances.
- When an instance becomes unhealthy, Auto Scaling can launch a replacement instance.

## 7. Questions and Answers

### 1. Why does the page show a different host name when you refresh it?

The page includes the hostname of the EC2 instance that answered the request. The Application Load Balancer forwards each request to a healthy target in its Target Group. When I refreshed the page, the ALB could send the next request to a different EC2 instance, whose hostname was different. This demonstrates that requests are being distributed across the instances; it does not mean that one instance changed its hostname.

### 2. After you stopped `httpd`, the instance was still *running* in EC2, but the target group marked it *unhealthy*. What did the health check test, and why did the instance fail it?

EC2's **running** state indicates that the virtual machine is powered on; it does not confirm that the web application is working.

The Target Group health check sent an HTTP request to the configured path `/` on port 80 and expected an HTTP `200` response. After `httpd` was stopped, the instance could no longer serve the page on port 80. The health check received no successful response, so the Target Group marked the instance unhealthy.

### 3. Who replaced the failed instance: the load balancer, the target group, or the Auto Scaling group? Explain the role of each one.

The **Auto Scaling group** replaced the failed instance. The services have different responsibilities:

- The **Application Load Balancer** accepts client requests and forwards them to healthy registered targets.
- The **Target Group** registers the EC2 instances and runs health checks to report whether each target is healthy.
- The **Auto Scaling group** uses health status (the group was configured with ELB health checks) to identify an unhealthy instance and launch a replacement to maintain capacity.

The load balancer and Target Group identify and route around the unhealthy target; they do not launch replacement EC2 instances.

### 4. With desired 2, minimum 2 and maximum 3, how many instances run normally? In what situation could there be 3?

Normally, the Auto Scaling group runs **2 instances**, matching its desired capacity. The minimum of 2 prevents it from scaling below two, and the maximum of 3 caps its capacity.

It could run **3 instances** if a scaling policy increases desired capacity in response to demand, up to the maximum of 3. A replacement operation may also temporarily have an additional instance during recovery, depending on how the Auto Scaling group performs the replacement and its capacity settings.

### 5. The instances' security group allows HTTP from anywhere. How could you change it so that the instances accept HTTP **only** from the load balancer?

Keep the load balancer security group's inbound HTTP rule on TCP port 80 from the intended client range (in this lab, `0.0.0.0/0`). In the EC2 instances' security group, remove the inbound HTTP rule that allows `0.0.0.0/0` and add a rule for TCP port 80 whose **source is the load balancer's security group ID** (`LoadBalancerSecurityGroup`).

This security-group reference allows HTTP from network interfaces associated with the load balancer's security group, rather than directly from arbitrary internet clients. Keep any other required rules, such as SSH, separately restricted to trusted sources or remove them if not needed.

---

## 8. Problems and How I Solved Them

### Problem 1 — The hostname stayed the same after refreshing the page

**Solution:** I refreshed the ALB DNS endpoint several times and confirmed that multiple targets were healthy and registered in the Target Group. The ALB can choose a healthy target for each request, but repeated requests are not guaranteed to alternate between instances.

### Problem 2 — The target was unhealthy even though the EC2 instance was running

**Solution:** I checked the Target Group health-check path, protocol, port, and expected success code. I also verified that Apache (`httpd`) was running and listening on port 80, and that the instance security group allowed HTTP from the ALB security group.

### Problem 3 — No replacement instance appeared after the target became unhealthy

**Solution:** I verified that the Target Group was attached to the Auto Scaling group, the Auto Scaling group used ELB health checks, and its minimum and desired capacities were set as intended. I also checked the Auto Scaling activity history for launch failures or capacity limits.

### Problem 4 — The ALB could not connect to the EC2 instances

**Solution:** I confirmed that the ALB security group allowed inbound HTTP from clients and that the instance security group allowed inbound HTTP from the ALB security group. I also checked that the instances were registered in the correct Target Group and that Apache was serving the health-check path.

---

## 9. Conclusion

In this lab, I learned how to configure an Application Load Balancer and an EC2 Auto Scaling Group using AWS.

I also learned how to create security groups, configure a launch template, register EC2 instances in a target group, and monitor instance health.

The most important concept I learned is that **Load Balancing and Auto Scaling work together**. Load Balancing distributes incoming traffic across healthy instances, while Auto Scaling helps maintain the required number of instances and replace unhealthy ones.

This setup improves application availability, reliability, and scalability.

---

**Repository:** `CC-GIC-e20221538`  
**Lab:** AWS Cloud Lab 2  
**Region:** `us-east-1`
