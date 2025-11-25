# GCP Infrastructure as Code
# Cloud Data Pipeline - GCP Resources

terraform {
  required_version = ">= 1.0"
  
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# Cloud Storage Bucket
resource "google_storage_bucket" "data_bucket" {
  name          = var.bucket_name
  location      = var.region
  force_destroy = false
  
  versioning {
    enabled = true
  }
  
  labels = {
    environment = var.environment
    project     = var.project_name
  }
}

# BigQuery Dataset
resource "google_bigquery_dataset" "data_dataset" {
  dataset_id  = var.dataset_id
  location    = var.region
  description = "Dataset for cloud data pipeline"
  
  labels = {
    environment = var.environment
    project     = var.project_name
  }
}

# BigQuery Table
resource "google_bigquery_table" "processed_data" {
  dataset_id = google_bigquery_dataset.data_dataset.dataset_id
  table_id   = "processed_data"
  
  schema = jsonencode([
    {
      name = "id"
      type = "STRING"
      mode = "REQUIRED"
    },
    {
      name = "timestamp"
      type = "TIMESTAMP"
      mode = "REQUIRED"
    },
    {
      name = "data"
      type = "STRING"
      mode = "NULLABLE"
    }
  ])
  
  labels = {
    environment = var.environment
    project     = var.project_name
  }
}

# Cloud Function for transformation
resource "google_cloudfunctions_function" "transform_function" {
  name        = "${var.project_name}-transform"
  description = "Data transformation function"
  runtime     = "python311"
  
  available_memory_mb   = 256
  source_archive_bucket = google_storage_bucket.data_bucket.name
  source_archive_object = "functions/transform.zip"
  trigger {
    http_trigger {}
  }
  
  entry_point = "transform"
  
  environment_variables = {
    BUCKET_NAME = google_storage_bucket.data_bucket.name
    DATASET_ID  = google_bigquery_dataset.data_dataset.dataset_id
  }
}

# Variables
variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "region" {
  description = "GCP region"
  type        = string
  default     = "us-central1"
}

variable "bucket_name" {
  description = "Cloud Storage bucket name"
  type        = string
}

variable "dataset_id" {
  description = "BigQuery dataset ID"
  type        = string
  default     = "data_pipeline"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "cloud-data-pipeline"
}

variable "environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "dev"
}

# Outputs
output "bucket_name" {
  description = "Cloud Storage bucket name"
  value       = google_storage_bucket.data_bucket.name
}

output "dataset_id" {
  description = "BigQuery dataset ID"
  value       = google_bigquery_dataset.data_dataset.dataset_id
}

output "function_url" {
  description = "Cloud Function URL"
  value       = google_cloudfunctions_function.transform_function.https_trigger_url
}

