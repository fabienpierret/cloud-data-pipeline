# Cloud Data Pipeline

**Production-ready cloud data pipeline on AWS/GCP with Infrastructure as Code. Demonstrates cloud computing skills essential for Data Engineers in 2025.**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-S3%20%7C%20Lambda-blue.svg)](https://aws.amazon.com/)
[![GCP](https://img.shields.io/badge/GCP-BigQuery-orange.svg)](https://cloud.google.com/)
[![Terraform](https://img.shields.io/badge/Terraform-Infrastructure-purple.svg)](https://www.terraform.io/)
[![Tests](https://github.com/fabienpierret/cloud-data-pipeline/workflows/CI/badge.svg)](https://github.com/fabienpierret/cloud-data-pipeline/actions)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 Overview

Cloud Data Pipeline is a production-ready ETL pipeline deployed on cloud platforms (AWS/GCP). It demonstrates cloud computing skills, Infrastructure as Code (Terraform), and cloud-native data engineering - essential skills for Data Engineers in 2025.

**Key Highlights** :
- ✅ **Cloud Computing** : AWS (S3, Lambda, Glue) and GCP (BigQuery, Dataflow)
- ✅ **Infrastructure as Code** : Terraform for cloud resources
- ✅ **ETL Pipeline** : Extract, Transform, Load on cloud
- ✅ **Serverless** : Lambda functions for processing
- ✅ **CI/CD** : Automated deployment with GitHub Actions

---

## 🛠️ Technologies

- **Python** 3.11+
- **AWS** : S3, Lambda, Glue, IAM
- **GCP** : BigQuery, Cloud Storage, Cloud Functions
- **Terraform** : Infrastructure as Code
- **boto3** : AWS SDK
- **google-cloud** : GCP SDK
- **Docker** : Containerization

---

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              Cloud Data Pipeline Architecture                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐         ┌──────────────┐               │
│  │   Data       │         │   Cloud       │               │
│  │   Source     │────────▶│   Storage     │               │
│  │   (API/File) │         │  (S3/Bucket)  │               │
│  └──────────────┘         └──────┬───────┘               │
│                                   │                         │
│                                   ▼                         │
│                          ┌──────────────┐                  │
│                          │   Lambda/    │                  │
│                          │   Function   │                  │
│                          │  (Transform) │                  │
│                          └──────┬───────┘                  │
│                                 │                           │
│                                 ▼                           │
│                          ┌──────────────┐                  │
│                          │   Data       │                  │
│                          │   Warehouse  │                  │
│                          │ (BigQuery/   │                  │
│                          │  Redshift)   │                  │
│                          └──────────────┘                  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Infrastructure as Code (Terraform)           │  │
│  │  - S3 Buckets, Lambda Functions, IAM Roles, etc.     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Key Features

### **1. AWS Pipeline**
- **S3** : Data storage and staging
- **Lambda** : Serverless data transformation
- **Glue** : ETL orchestration (optional)
- **IAM** : Secure access management

### **2. GCP Pipeline**
- **Cloud Storage** : Data storage
- **BigQuery** : Data warehouse
- **Cloud Functions** : Serverless processing
- **Dataflow** : Stream processing (optional)

### **3. Infrastructure as Code**
- **Terraform** : Define all cloud resources
- **Modular** : Reusable modules
- **Versioned** : Git-controlled infrastructure

### **4. CI/CD**
- **GitHub Actions** : Automated deployment
- **Terraform Apply** : Infrastructure updates
- **Testing** : Automated tests before deployment

---

## 💻 Usage

### AWS Pipeline

```python
from cloud_pipeline.aws import AWSPipeline

# Initialize AWS pipeline
pipeline = AWSPipeline(
    bucket_name="my-data-bucket",
    region="us-east-1"
)

# Extract data
data = pipeline.extract(source="s3://source-bucket/data.csv")

# Transform
transformed = pipeline.transform(data)

# Load to S3
pipeline.load(transformed, destination="s3://dest-bucket/processed/")
```

### GCP Pipeline

```python
from cloud_pipeline.gcp import GCPPipeline

# Initialize GCP pipeline
pipeline = GCPPipeline(
    project_id="my-project",
    dataset_id="my_dataset"
)

# Extract data
data = pipeline.extract(source="gs://source-bucket/data.csv")

# Transform
transformed = pipeline.transform(data)

# Load to BigQuery
pipeline.load(transformed, table="processed_data")
```

### Terraform Deployment

```bash
# Initialize Terraform
cd terraform/aws
terraform init

# Plan infrastructure
terraform plan

# Apply infrastructure
terraform apply
```

---

## 🧪 Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

---

## 🐳 Docker

```bash
# Build Docker image
docker build -t cloud-data-pipeline .

# Run with Docker Compose
docker-compose up
```

---

## ☁️ Cloud Setup

### AWS Setup

1. Create AWS account (free tier available)
2. Configure AWS credentials:
   ```bash
   aws configure
   ```
3. Deploy with Terraform:
   ```bash
   cd terraform/aws
   terraform apply
   ```

### GCP Setup

1. Create GCP project (free tier available)
2. Enable APIs:
   - BigQuery API
   - Cloud Storage API
   - Cloud Functions API
3. Authenticate:
   ```bash
   gcloud auth application-default login
   ```
4. Deploy with Terraform:
   ```bash
   cd terraform/gcp
   terraform apply
   ```

---

## 📝 Status

**Phase** : Completed - Production-ready cloud data pipeline

**Completed** :
- ✅ AWS pipeline (S3, Lambda)
- ✅ GCP pipeline (BigQuery, Cloud Storage)
- ✅ Terraform infrastructure
- ✅ CI/CD with GitHub Actions
- ✅ Unit tests with pytest
- ✅ Docker containerization

---

## 🔗 Links

- **Portfolio** : [fabienpierret.github.io](https://fabienpierret.github.io)
- **Author** : [Fabien Pierret](https://github.com/fabienpierret)

---

## 📄 License

MIT License - See LICENSE file for details

---

**Built with ❤️ for demonstrating cloud computing and Infrastructure as Code skills (2025 job market)**

