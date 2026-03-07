
# DataLab — Local Data Platform Reference (Spark + Airflow + ClickHouse)

## Architecture TL;DR

DataLab implements a simplified analytical data platform that runs entirely locally.

```
data/ → MinIO → Spark ↔ Hive Tables (HDFS) → ClickHouse → Superset
                     ↑
                   Airflow
```

Raw dataset files are uploaded to **MinIO (S3)**.  
**Spark** reads the data using the **S3A connector**, performs transformations, and writes results to:

- **Hive tables stored on HDFS** (structured / curated layer)
- **ClickHouse** (analytical serving layer)

Spark can both **write and read Hive tables**, enabling multi‑stage data pipelines.

**Airflow** orchestrates Spark jobs, and **Superset** is used for data exploration and dashboards.

---

## Overview

DataLab is a local analytical data platform designed for experimenting with modern data stack components.

The platform implements an end‑to‑end analytical pipeline:

MinIO (S3) → Spark ↔ Hive Tables (HDFS) → ClickHouse → Superset

Airflow orchestrates Spark jobs running on a Spark Standalone cluster.

The project focuses on reproducible local infrastructure, transparent data flows, and a modular architecture that can be extended with additional data sources and processing pipelines. The platform is intended as a playground for building and testing data pipelines and platform patterns used in production data systems.

---

## Architecture

The diagram below shows the logical layers of the platform.

```mermaid
flowchart LR

subgraph Data Sources
A[Yelp Dataset]
end

subgraph Raw Storage
B[MinIO / S3 Raw Data Lake]
end

subgraph Processing
C[Spark Standalone Cluster]
end

subgraph Curated Storage
D[Hive Tables (HDFS)]
end

subgraph Metadata
M[Hive Metastore]
end

subgraph Serving Layer
E[ClickHouse Analytical DB]
end

subgraph Orchestration
F[Airflow Scheduler]
end

subgraph BI Layer
G[Superset Dashboards]
end

A --> B
B --> C

C --> D
D --> C

D --> M

C --> E
E --> G

F --> C
```

---

## Platform Components

The platform is composed of several logical layers commonly found in modern analytical systems.

### Raw Storage Layer

**MinIO (S3 compatible storage)**

- Stores raw dataset files
- Acts as the **raw data lake**
- Spark reads data using the S3A connector

### Processing Layer

**Apache Spark (Standalone Cluster)**

- Distributed processing engine
- Reads raw data from MinIO
- Performs transformations and aggregations
- Writes **curated datasets to Hive tables**
- Reads Hive tables for further processing stages
- Publishes analytical datasets to ClickHouse

### Curated Storage Layer

**Hive Tables (stored on HDFS)**

- Structured curated datasets produced by Spark
- Stored in the Hive warehouse directory on **HDFS**
- Act as an intermediate analytical layer

### Metadata Layer

**Hive Metastore**

- Stores metadata for Hive tables
- Maintains schemas and table locations
- Enables Spark and Hive to access structured datasets

**HiveServer2**

- SQL interface for Hive tables
- Used for schema initialization and validation

### Analytical Serving Layer

**ClickHouse**

- Columnar analytical database
- Stores analytical datasets for querying
- Optimized for OLAP workloads

### Orchestration Layer

**Apache Airflow**

- Schedules and orchestrates Spark jobs
- Manages pipeline execution
- Coordinates data processing tasks

### Visualization Layer

**Apache Superset**

- Connects to ClickHouse
- Provides dashboards and data exploration
- Used for analytics and visualization

---

## Data Pipeline

The platform processes data using the following pipeline:

1. **Dataset ingestion**  
   Raw Yelp dataset files (`business.json`, `review.json`) are placed in the local `data/` directory.

2. **Object storage bootstrap**  
   During platform startup, the `minio-init` container uploads the dataset into the MinIO bucket.

3. **Raw data storage**  
   Files are stored in the data lake using a structured layout:

```
s3a://raw/yelp/business/full/business.json
s3a://raw/yelp/review/full/review.json
```

4. **Distributed processing**  
   Spark jobs read raw data from MinIO using the **S3A connector**.

5. **Curated layer creation**  
   Spark transforms raw datasets and writes structured tables into **Hive (stored on HDFS)**.

6. **Serving layer publication**  
   Spark publishes analytical datasets from the curated layer into **ClickHouse**.

7. **Analytics and visualization**  
   Superset connects to ClickHouse and provides dashboards for exploring the processed data.

---

## Project Goals

This project explores how a modern analytical platform can be assembled from open‑source components.

Key goals:

- reproducible local data platform
- clear separation of **raw, curated, and serving layers**
- Spark‑based data pipelines
- orchestration using Airflow
- analytical serving via ClickHouse
- BI layer using Superset

---

## Technology Stack

- Docker / Docker Compose
- Apache Spark
- Apache Hive Metastore
- HDFS
- MinIO (S3 compatible storage)
- Apache Airflow
- ClickHouse
- Apache Superset
