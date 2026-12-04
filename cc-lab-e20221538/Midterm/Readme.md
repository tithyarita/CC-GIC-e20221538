# Midterm Practical Exam - Variant 12 (Allow-List Network ACLs and an Incident IP Block)

- **Student name:** Neth Tithyarita
- **Student ID:** e20221538
- **Learner Lab user name:** voclabs/user5623093=NETH_TITHYARITA
- **Blocked public IP:** 203.144.92.206/32
- **Date completed:** 2026-12-04

## 1. Create the Custom VPC

1. Open the VPC console and create a VPC named `fw-vpc`.
2. Set the IPv4 CIDR block to `10.86.0.0/16`.
3. Create subnet `fw-web-sub` with CIDR `10.86.1.0/24`.
4. Create subnet `fw-app-sub` with CIDR `10.86.2.0/24`.
5. Create and attach Internet Gateway `fw-igw` to `fw-vpc`.
6. Create route table `fw-pub-rt`, add route `0.0.0.0/0` to `fw-igw`, and associate it with both subnets.

![fw-vpc subnets and route table](images/01-fw-vpc-subnets.png)

## 2. Configure the Allow-List NACLs

### 2.1 Configure `fw-web-nacl`

1. Create `fw-web-nacl`.
2. Associate it with the `fw-web-sub` subnet.
3. Allow inbound HTTP and SSH traffic.
4. Allow inbound TCP port 8080 from `10.86.2.0/24`.
5. Allow inbound ephemeral ports for return traffic.
6. Allow outbound HTTP, HTTPS, SSH, TCP 8080, and the required ephemeral ports.

![fw-web-nacl rules](images/02-fw-web-nacl-rules.png)

### 2.2 Configure `fw-app-nacl`

1. Create `fw-app-nacl`.
2. Associate it with the `fw-app-sub` subnet.
3. Allow inbound TCP 8080 only from `10.86.1.0/24`.
4. Deny other direct internet traffic on TCP 8080.
5. Allow inbound SSH and ephemeral ports for return traffic.
6. Allow outbound HTTP, HTTPS, SSH, and ephemeral ports.

![fw-app-nacl rules](images/03-fw-app-nacl-rules.png)

## 3. Run the Acceptance Tests

### 3.1 Verify Direct Internet Access Is Blocked

1. Confirm that `fw-app-sg` allows TCP port 8080 from `0.0.0.0/0`.
2. From the internet, try to open `http://<app-public-ip>:8080`.
3. Confirm that the request is blocked by `fw-app-nacl`.

![Internet 8080 blocked despite fw-app-sg](images/04-app-8080-blocked.png)

### 3.2 Verify Web-to-App and Update Traffic

1. Connect to `fw-web` by SSH.
2. Run `curl http://<app-private-ip>:8080`.
3. Confirm that the web server receives a response from the app server.
4. Run `sudo dnf makecache --refresh`.
5. Confirm that the command completes and creates the metadata cache.

![Web to app and software updates](images/05-web-to-app-and-updates.png)

### 3.3 Verify the Web Tier in a Browser

1. Open `http://<web-public-ip>` in a browser.
2. Confirm that the page shows the WEB TIER title.
3. Confirm that the page shows the student name and student ID.

![Web tier through the browser](images/06-browser-web-tier.png)

## 4. Block the Incident Public IP

1. Find the public IP address of the laptop or browser.
2. Record the address with a `/32` CIDR suffix.
3. Open the inbound rules for `fw-web-nacl`.
4. Add a **DENY** rule for TCP port 80.
5. Set the source to `<blocked-public-ip>/32`.
6. Set rule number `90`, which is evaluated before the allow rule.
7. Save the NACL rules.

![DENY rule for my /32](images/07-block-my-ip-rule.png)

### 4.1 Verify the Incident Block

1. Open the web-tier public address from the blocked browser.
2. Confirm that the browser request is blocked.
3. Open AWS CloudShell.
4. Use CloudShell to request the web-tier public address.
5. Confirm that CloudShell can still reach the WEB TIER page.

![Browser blocked, CloudShell allowed](images/08-blocked-vs-cloudshell.png)

## 5. README Question

**Why no Security Group could do it (1-3 sentences):**

No Security Group can add the specific DENY rule. Security Groups are stateful and support allow rules only, so they cannot explicitly reject traffic from one public IP while continuing to allow everyone else. The Network ACL is stateless and can evaluate an explicit DENY rule before an HTTP ALLOW rule, which blocks only the `/32` incident IP.

## Clean-Up Confirmation

- [ ] `fw-web`, `fw-app`, `fw-web-sg`, `fw-app-sg`, `fw-igw`, and `fw-vpc` (with both NACLs) deleted.
