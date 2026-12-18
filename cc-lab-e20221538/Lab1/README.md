# Lab 1: Amazon EC2 (Hands-on)

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

## 1. Overview

This lab introduces Amazon Elastic Compute Cloud (Amazon EC2), an AWS service that provides virtual servers in the cloud.

The lab consists of two parts:
- **Part 1.1: Guided Walkthrough** – Launch and configure an EC2 instance and host a simple web page using Apache.
- **Part 1.2: EC2 Challenge** – Independently create and configure an EC2 instance to host a web page with a specified message.

## 2. Objectives

- Understand the basic concepts of Amazon EC2.
- Create and configure an EC2 security group.
- Create an SSH key pair.
- Launch an EC2 instance using Amazon Linux 2023.
- Connect to an EC2 instance using SSH.
- Install and configure the Apache web server.
- Host a simple HTML page on an EC2 instance.
- Access the web application through the instance's public IP address.

## 3. AWS Services and Tools Used

| Service / Tool | Purpose |
|---|---|
| Amazon EC2 | Launch and manage virtual servers. |
| Security Groups | Control inbound network traffic. |
| Key Pair | Authenticate SSH connections to EC2. |
| Amazon Linux 2023 | Operating system for the EC2 instance. |
| Apache HTTP Server | Host and serve the web page. |
| SSH | Connect remotely to the Linux instance. |

## 4. Part 1.1: Guided Walkthrough

### Step 1: Create a Security Group

Created a security group named `aws-bootstrap-security-group`.

Configured inbound rules:
- SSH – TCP port 22 – Anywhere IPv4 (`0.0.0.0/0`).
- HTTP – TCP port 80 – Anywhere IPv4 (`0.0.0.0/0`).

The security group allows SSH connections for server administration and HTTP requests for accessing the website.

**Screenshot:**

![EC2 Security Group](images/01-security-group.jpg)

### Step 2: Create a Key Pair

Created a key pair named `aws-bootstrap-key-pair`.

- Key pair type: RSA
- Private key format: `.pem`

The downloaded private key is used to authenticate and securely connect to the EC2 instance through SSH.

**Screenshot:**

![EC2 Key Pair](images/02-key-pair.jpg)

### Step 3: Launch an EC2 Instance

Created an EC2 instance named `aws-bootstrap-instance`.

Configuration:
- AMI: Amazon Linux 2023
- Instance type: `t2.micro`
- Storage: 8 GiB gp3
- Security group: `aws-bootstrap-security-group`
- Key pair: `aws-bootstrap-key-pair`

**Screenshot:**

![EC2 Instance Details](images/03-instance-details.jpg)

### Step 4: Configure User Data

Used the User Data script to automatically install and configure the Apache web server when the EC2 instance starts.

The script installs Apache, starts the service, enables it to start automatically, and creates an HTML page.

The web page displays:

`Hello World from Educative (hostname)`

**Screenshot:**

![EC2 Web Server Test](images/04-browser-test.jpg)

### Step 5: Connect to the EC2 Instance

Connected to the EC2 instance using SSH and the downloaded private key.

After connecting, checked the server configuration and Apache web server status.

**Screenshot:**

![SSH Connection](images/05-ssh-connection.jpg)

### Step 6: Test the Web Server

Copied the EC2 instance's public IPv4 address and opened it in a web browser using HTTP.

The browser displayed the Hello World message, confirming that the Apache web server was running successfully.

## 5. Part 1.2: EC2 Challenge

### Step 1: Launch an EC2 Instance

Created a new Linux EC2 instance to complete the challenge independently.

Required configuration:
- Operating system: Linux
- Instance type: `t2.micro`
- Public IPv4 address: Enabled
- Storage: 10 GiB
- Security group: Allows SSH (port 22) and HTTP (port 80).

**Screenshot:**

![Challenge EC2 Instance](images/06-challenge-launch.jpg)

### Step 2: Install and Configure the Web Server

Connected to the EC2 instance and installed an Apache or Nginx web server.

Configured the web server to start and serve a custom HTML page.

**Screenshot:**

![Challenge Security Group](images/07-challenge-security-group.jpg)

### Step 3: Create the Challenge Web Page

Created an HTML page containing the required message:

`Welcome to the EC2 Challenge`

**Screenshot:**

![Challenge Instance](images/08-challenge-instance.jpg)

### Step 4: Test the Challenge

Opened the instance's public IPv4 address in a web browser using HTTP.

Verified that the page displayed the required challenge message.
3
**Screenshot:**

![Challenge Terminal Configuration](images/09-challenge-terminal.jpg)

![Challenge Browser Result](images/10-challenge-browser.jpg)

## 6. Expected Results

After completing the lab:

- Successfully launched an EC2 instance using Amazon Linux 2023.
- Configured security groups to allow SSH and HTTP traffic.
- Connected to the Linux instance remotely.
- Installed and started the Apache web server.
- Hosted a simple web page on the EC2 instance.
- Accessed the web page through its public IPv4 address.
- Completed the EC2 Challenge by displaying the required message.

## 7. Screenshots

Screenshots documenting the Guided Walkthrough and EC2 Challenge are stored in the `images` folder.

The screenshot files follow the required naming sequence, from:

- `01-security-group.jpg`
- `...`
- `10-challenge-browser.jpg`

## 8. Questions and Answers

### 1. Your security group has an SSH rule and an HTTP rule. What does each one let you do? What would stop working if you deleted the HTTP rule?

- **SSH (TCP port 22)** allows an SSH client with the matching private key to connect to the Linux instance for command-line administration. In this lab, the rule allows connections from anywhere; for better security, SSH should be limited to a trusted IP address or network.
- **HTTP (TCP port 80)** allows web browsers to send unencrypted web requests to the instance's web server.

If the HTTP rule were deleted, the web server could still be running and SSH access could still work, but browsers could not reach the website through the instance's public IP address on port 80. The security group would block that inbound traffic.

### 2. In Part 1.1 you never logged in to install the web server. What installed it, and when did it run?

The EC2 **User Data** script installed Apache (`httpd`). EC2's cloud-init service runs the user-data script during the instance's initial boot, after launch. The script installs Apache, starts it, enables it to start after reboots, and writes the HTML page. SSH was not required for this initial setup.

### 3. Why does the web page open with `http://` but not with `https://`?

The web server and security group were configured for HTTP on port 80, but the lab did not configure HTTPS on port 443. HTTPS requires a TLS certificate and a web-server HTTPS listener/configuration. Without those, a request to `https://` cannot establish a secure connection, even if the HTTP site works.

### 4. Part 1.2 asked for a 10 GiB root volume. Where in the launch settings did you set it, and how can you check the size on the running instance?

During instance launch, set the root volume size in the **Configure storage** section, in the root volume's **Size (GiB)** field, before selecting **Launch instance**.

To check after launch:

1. In the EC2 console, select the instance and open its **Storage** tab. Follow the root device's EBS volume ID and check the volume size in the EBS console.
2. Or connect to the Linux instance and run `lsblk` to inspect the block-device size. Run `df -h /` to check the size of the mounted root filesystem.

The EC2/EBS console shows the provisioned volume size; `df -h /` reports filesystem capacity, which can differ slightly due to filesystem formatting and reserved space.

---

## 9. Problems and How I Solved Them

### Problem 1 — The web page could not be reached

**Solution:** I checked that the instance had a public IPv4 address, that its security group allowed inbound HTTP on TCP port 80, and that Apache was running. I also confirmed that I used the instance's current public IP address and an `http://` URL.

### Problem 2 — SSH could not connect to the instance

**Solution:** I verified that inbound SSH on TCP port 22 was allowed from my current public IP address, the instance was running and reachable, and I was using the matching private key with the correct file permissions and username for the AMI.

### Problem 3 — Apache or the web page was not installed automatically

**Solution:** I checked that the User Data script was entered before launch and that the instance had outbound network access to download packages. I reviewed the cloud-init output at `/var/log/cloud-init-output.log` and checked Apache's status with `sudo systemctl status httpd`.

### Problem 4 — The root volume size did not match the challenge requirement

**Solution:** I checked the root EBS volume size in the EC2 instance's **Storage** tab and compared it with `lsblk` and `df -h /` from the instance. The root volume size should be set to 10 GiB in **Configure storage** during launch.

---

## 10. Conclusion

In this lab, I learned how to launch and configure virtual servers using Amazon EC2.

I gained practical experience creating security groups, generating SSH key pairs, connecting to Linux instances, installing Apache, and hosting web pages.

The lab also helped me understand how cloud servers can host web applications and how security groups control network access.

Overall, this hands-on exercise provided a foundation for understanding AWS cloud computing and managing EC2 instances.

---

**Student ID:** `e20221538`  
**AWS Region:** `us-east-1`  
**Lab:** Amazon EC2 (Hands-on)