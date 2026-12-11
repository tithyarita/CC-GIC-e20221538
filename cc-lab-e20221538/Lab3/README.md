
# Cloud Lab 3 — Understanding AWS Storage Options

**Name:** Neth Tithyarita  
**Student ID:** e20221538  
**Course:** Cloud Computing  
**Region:** US East (N. Virginia) — `us-east-1`

---

## 1. Objectives

The objectives of this lab were:

- Create an Amazon S3 bucket, upload files, and host a static website.
- Create and attach an Amazon EBS volume to an EC2 instance.
- Format and mount the EBS volume.
- Move an EBS volume between two EC2 instances and verify data persistence.
- Create an Amazon EFS file system and mount it to multiple EC2 instances.
- Compare S3, EBS, and EFS storage services.

---

## 2. Part 2.1 — Amazon S3

### Task 1: Create a bucket and upload files

I created an S3 bucket named `YOUR-BUCKET-NAME` in the `us-east-1` region.

I uploaded two files:

- `index.html`
- `error.html`

![S3 bucket list](images/01-s3-bucket-list.png)

![S3 objects](images/02-s3-objects.png)

### Task 2: Enable static website hosting

I enabled static website hosting and configured:

- Index document: `index.html`
- Error document: `error.html`

I added a bucket policy allowing public read access using the `s3:GetObject` action.

After configuring the bucket policy, I opened the website endpoint and verified that the website was displayed successfully.

![S3 website](images/03-s3-website.png)

---

## 3. Part 2.2 — Amazon EBS

### Task 3: Launch EC2 instances

I launched two Ubuntu EC2 instances:

- `instance-1`
- `instance-2`

Both instances were located in the `us-east-1a` Availability Zone.

### Task 4: Create an EBS volume

I created an additional EBS volume with the following configuration:

| Configuration | Value |
|---|---|
| Volume type | gp3 |
| Size | 8 GiB |
| Availability Zone | us-east-1a |
| Name | Backup Volume |

### Task 5: Attach and mount the volume

I attached the Backup Volume to `instance-1`.

I used `lsblk` to identify the attached block device. I formatted the disk using the ext4 file system and mounted it to `/mnt/my-ebs-volume`.

I created a test file named `testfile.txt`.

![EBS volumes](images/04-ebs-volumes.png)

![EBS block devices](images/05-ebs-lsblk.png)

### Task 6: Move the volume to another instance

I unmounted and detached the EBS volume from `instance-1`.

Then I attached it to `instance-2`, mounted it, and read the existing test file.

The file remained available after moving the volume to another EC2 instance.

![EBS file on instance 2](images/06-ebs-second-instance.png)

---

## 4. Part 2.3 — Amazon EFS

### Task 7: Create an EFS file system

I created an EFS file system named `clab-efs` using the Regional configuration.

I configured mount targets in:

- `us-east-1a`
- `us-east-1b`

I also created a security group that allowed NFS traffic on TCP port 2049.

![EFS file system](images/07-efs-file-system.png)

### Task 8: Launch a third EC2 instance

I launched `instance-3` in the `us-east-1b` Availability Zone.

### Task 9: Mount the EFS file system

I installed the Amazon EFS utilities on `instance-1` and `instance-3`.

I mounted the same EFS file system on both EC2 instances.

### Task 10: Share files

On `instance-1`, I created the file:

`file_from_1.txt`

The file contained:

"Creating a sample file from instance 1"

On `instance-3`, I listed the EFS directory and read the same file.

This demonstrated that multiple EC2 instances can access the same shared file system.

![EFS write from instance 1](images/08-efs-write.png)

![EFS read from instance 3](images/09-efs-read.png)

---

## 5. Comparison of AWS Storage Services

| Feature | Amazon S3 | Amazon EBS | Amazon EFS |
|---|---|---|---|
| Storage type | Object storage | Block storage | File storage |
| Access | Through API/HTTP | Attached to EC2 | Shared through network |
| Sharing | Objects accessible according to permissions | Typically attached to one instance at a time | Multiple instances simultaneously |
| Scalability | Highly scalable object storage | Volume capacity is configured | Automatically scales |
| Main use | Backups, files, static websites | OS disks, databases, application disks | Shared files between servers |

---

## 6. Questions and Answers

### 1. After you turned on static website hosting, the endpoint first answered **403 Forbidden**. Why, and what changed after you added the bucket policy?

Amazon S3 Block Public Access was still preventing the objects from being read anonymously. The default bucket policy did not allow the website endpoint to perform `s3:GetObject` for visitors. Static website hosting enabled the endpoint, but it did not automatically make the objects public.

After I added a bucket policy that allowed the `s3:GetObject` action to `Principal: "*"`, anonymous visitors were authorized to read the objects. The website endpoint could then retrieve `index.html` and `error.html`, so the `403 Forbidden` response changed to the expected website response.

Both static website hosting and the bucket policy must be configured correctly. Block Public Access settings must also permit the required public access.

### 2. `testfile.txt` was still there after you moved **Backup Volume** to `instance-2`. What would have happened to a file saved on `instance-1`'s **root** volume after terminating `instance-1`?

The `testfile.txt` file remained available because it was saved on the separate `Backup Volume`, an EBS volume that can persist independently of an EC2 instance. Unmounting and detaching the volume did not delete its data.

A file on `instance-1`'s root EBS volume would normally be deleted after terminating the instance when the root volume's **Delete on Termination** setting is enabled. This is the default setting for many EC2 root volumes. If Delete on Termination were disabled, the root volume and its file would remain as an unattached EBS volume after the instance was terminated.

The result depends on the root volume's Delete on Termination setting and whether a separate volume was used for the data.

### 3. Why did you run `mkfs` on `instance-1` but not on `instance-2`?

I ran `mkfs.ext4` on `instance-1` because the new EBS volume was blank and needed to be formatted with a file system before it could be mounted and used as a directory.

I did not run `mkfs` on `instance-2` because the same volume already contained an ext4 file system and `testfile.txt`. Formatting it again on `instance-2` would destroy the existing file-system information and its data. After the volume was attached to `instance-2`, only a mount operation was needed.

### 4. Why could `instance-1` and `instance-3` use the EFS file system at the same time, when an EBS volume had to be detached first? Why did they have to be in the subnets of the mount targets?

EFS is a managed network file system that is designed for multiple EC2 instances to mount and use it at the same time. The instances accessed the same EFS storage through separate network mount targets.

A standard EBS volume is block storage that is typically attached to only one EC2 instance at a time. If the same EBS volume remained attached to `instance-1`, it could not be attached to `instance-2` without first being detached and unmounted. This prevented concurrent filesystem operations that could damage the file system.

`instance-1` and `instance-3` had to be in the Availability Zones or subnets associated with EFS mount targets. An EFS mount target is a network endpoint in a specific subnet. The instance uses a mount target in or reachable from its subnet, so the EC2 security groups and subnet routing must allow NFS traffic on TCP port 2049.

### 5. For each need, choose S3, EBS or EFS and give one reason:

| Need | Storage | Reason |
|---|---|---|
| (a) A website's images | Amazon S3 | S3 stores objects and can serve static files through a website endpoint or a CDN-backed object URL. |
| (b) The disk of a database server | Amazon EBS | EBS provides persistent block storage that an EC2 database server can format and access like a local disk. |
| (c) A folder shared by several web servers | Amazon EFS | EFS provides a network file system that multiple EC2 instances can mount and use concurrently. |

---

## 7. Problems and How I Solved Them

### Problem 1 — The S3 website returned 403 Forbidden

**Solution:** I enabled static website hosting and added a bucket policy permitting `s3:GetObject` to public principals. I also verified that S3 Block Public Access settings allowed the bucket policy. This changed the endpoint from a denied request to a successfully displayed website.

### Problem 2 — The EBS volume was not visible after attachment

**Solution:** I used `lsblk` to identify the new block device. I then formatted only the blank volume with `mkfs`, created a mount directory, and mounted the device using `/mnt/my-ebs-volume`.

### Problem 3 — The EBS test file disappeared or was unavailable after moving the volume

**Solution:** I unmounted the volume before detaching it from `instance-1`. I attached it to `instance-2`, remounted it, and read `testfile.txt`. This preserved the ext4 file system and verified that EBS data persists independently of the EC2 instance.

### Problem 4 — An EC2 instance could not mount EFS

**Solution:** I verified that Amazon EFS utilities were installed, a mount target existed in the correct Availability Zone, and the security group allowed inbound TCP port 2049 for NFS traffic. I also verified that the EC2 instance and mount target were reachable through the selected subnet.

---

## 8. Conclusion

In this lab, I learned how to use three AWS storage services.

Amazon S3 is suitable for storing objects and hosting static websites.

Amazon EBS provides block storage that can be attached to EC2 instances. Its data persists independently of an instance and can be moved to another compatible instance.

Amazon EFS provides a shared network file system that can be mounted by multiple EC2 instances simultaneously.

The experiment demonstrated the differences between object storage, block storage, and file storage and how each service can be used for different cloud computing workloads.

---

## 9. Cleanup

After taking all required screenshots, I deleted the lab resources, including the EC2 instances, EBS volume, EFS file system, security groups, and S3 bucket.
