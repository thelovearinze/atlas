# Atlas

Real-time AWS Infrastructure Graph and Cloud Security Posture Management Platform.

Atlas discovers AWS infrastructure resources, maps relationships between cloud assets, identifies security risks, and visualizes cloud environments through an interactive infrastructure graph.

---

## Features

### Infrastructure Discovery

Atlas automatically discovers:

* VPCs
* Subnets
* Route Tables
* Internet Gateways
* Security Groups
* EC2 Instances

---

### Infrastructure Relationship Mapping

Atlas builds infrastructure relationships including:

* VPC → Subnet
* VPC → Route Table
* VPC → Security Group
* VPC → Internet Gateway
* Subnet → EC2 Instance

---

### Security Risk Detection

Atlas identifies cloud security risks such as:

* Security Groups open to the internet
* Public inbound access exposure
* High-risk cloud resources

Risky resources are automatically highlighted inside the infrastructure graph.

---

### Terraform Awareness

Atlas parses Terraform configurations and extracts infrastructure resources for visibility and future drift detection capabilities.

---

### Dashboard Metrics

Atlas provides:

* Total VPC count
* Total subnet count
* Total EC2 count
* Total security group count
* Total security risk count

---

## Architecture

AWS Environment

↓

Python Discovery Engine

↓

Infrastructure Graph Builder

↓

Risk Analysis Engine

↓

JSON Graph Export

↓

Interactive Frontend Dashboard

---

## Tech Stack

### Backend

* Python
* Boto3

### Infrastructure

* AWS
* Terraform

### Frontend

* HTML
* CSS
* JavaScript
* Vis Network

---

## Future Improvements

* IAM visualization
* Security Hub integration
* CloudTrail analysis
* Attack path simulation
* Terraform drift detection
* Multi-account AWS support
* Remediation recommendations
