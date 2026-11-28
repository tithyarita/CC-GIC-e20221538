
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

## 6. Conclusion

In this lab, I learned how to use three AWS storage services.

Amazon S3 is suitable for storing objects and hosting static websites.

Amazon EBS provides block storage that can be attached to EC2 instances. Its data persists independently of an instance and can be moved to another compatible instance.

Amazon EFS provides a shared network file system that can be mounted by multiple EC2 instances simultaneously.

The experiment demonstrated the differences between object storage, block storage, and file storage and how each service can be used for different cloud computing workloads.

---

## 7. Cleanup

After taking all required screenshots, I deleted the lab resources, including the EC2 instances, EBS volume, EFS file system, security groups, and S3 bucket.
