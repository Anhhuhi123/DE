
# DataLab — Local Data Platform Reference (Spark + Airflow + ClickHouse)

## Architecture TL;DR

DataLab implements a simplified analytical data platform that runs entirely locally.

```
data/ → MinIO → Spark → Hive / ClickHouse → Superset
                     ↑
                   Airflow
```

Raw dataset files are uploaded to **MinIO (S3)**.  
**Spark** reads the data using the **S3A connector**, performs transformations, and writes results to:

- **Hive** (structured storage / intermediate layer)
- **ClickHouse** (analytical serving layer)

**Airflow** orchestrates Spark jobs, and **Superset** is used for data exploration and dashboards.

---

## Overview

DataLab is a local analytical data platform designed for experimenting with modern data stack components.

The platform implements an end-to-end analytical pipeline:

MinIO (S3) → Spark → Hive → ClickHouse → Superset

Airflow orchestrates Spark jobs running on a Spark Standalone cluster.

The project focuses on reproducible local infrastructure, transparent data flows, and a modular architecture that can be extended with additional data sources and processing pipelines. The platform is intended as a playground for building and testing data pipelines and platform patterns used in production data systems.

---

## Modern Platform Architecture

The diagram below shows the logical layers of the platform similar to modern production data platforms.

```mermaid
flowchart LR

subgraph Data Sources
A[Yelp Dataset]
end

subgraph Storage Layer
B[MinIO / S3 Raw Data Lake]
end

subgraph Processing Layer
C[Spark Standalone Cluster]
end

subgraph Metadata Layer
D[Hive Metastore]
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
C --> E
F --> C
E --> G
```

---

## Platform Components

The platform is composed of several logical layers commonly found in modern analytical systems.

### Storage Layer

**MinIO (S3 compatible storage)**

- Stores raw dataset files
- Acts as the data lake for the platform
- Spark reads data using the S3A connector

### Processing Layer

**Apache Spark (Standalone Cluster)**

- Distributed processing engine
- Reads raw data from MinIO
- Performs transformations and aggregations
- Writes results to Hive and ClickHouse

### Metadata Layer

**Hive Metastore**

- Stores metadata for Spark tables
- Provides schema management
- Enables structured access to processed data

**HiveServer2**

- SQL interface for Hive tables
- Used for schema initialization and validation

### Analytical Serving Layer

**ClickHouse**

- Columnar analytical database
- Stores processed analytical datasets
- Optimized for fast OLAP queries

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

## Architecture

The platform consists of the following components:

- **MinIO** — object storage used as a raw data lake
- **Spark Standalone** — distributed data processing engine
- **Hive Metastore** — metadata catalog
- **HiveServer2** — SQL interface for Hive
- **ClickHouse** — analytical storage
- **Airflow** — workflow orchestration
- **Superset** — BI and visualization layer

```mermaid
flowchart LR

A[Yelp Dataset] --> B[MinIO / S3 Raw Layer]
B --> C[Spark Processing]
C --> D[Hive Metastore]
C --> E[ClickHouse Analytics]
E --> F[Superset Dashboards]
```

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

5. **Data transformation**  
   Spark performs transformations and writes results into:

- **Hive tables** (structured layer)
- **ClickHouse tables** (analytical layer)

6. **Analytics and visualization**  
   Superset connects to ClickHouse and provides dashboards for exploring the processed data.

---

## Project Goals

This project explores how a modern analytical platform can be assembled from open-source components.

Key goals:

- reproducible local data platform
- clear separation of storage, processing and analytics layers
- Spark-based data pipelines
- orchestration using Airflow
- analytical serving via ClickHouse
- BI layer using Superset

---

## Technology Stack

- Docker / Docker Compose
- Apache Spark
- Apache Hive Metastore
- MinIO (S3 compatible storage)
- Apache Airflow
- ClickHouse
- Apache Superset

---

## Dataset

This project uses the **Yelp Open Dataset** as a sample analytical workload.

Dataset source:

https://business.yelp.com/data/resources/open-dataset/

Required files:

```
business.json
review.json
```

Place the files in the `data` directory in the repository root:

```
data/
├── business.json
└── review.json
```

These files will be automatically uploaded to MinIO during platform bootstrap.

---

# Quick Start

1. Place dataset files in the repository:

```
data/business.json
data/review.json
```

2. Start the platform

```bash
docker compose up -d
```

3. Verify services

```bash
docker compose ps
```

4. Initialize database schemas

Hive:

```bash
MSYS_NO_PATHCONV=1 docker compose exec hiveserver2   beeline -u jdbc:hive2://localhost:10000/default   -f /workspace/ddl/01_hive_up.sql
```

ClickHouse:

```bash
MSYS_NO_PATHCONV=1 docker compose exec -T clickhouse   clickhouse-client --multiquery < ddl/02_clickhouse_up.sql
```

The platform is now ready for running Spark pipelines and exploring data in Superset.

---

# Prerequisites

Install:

- Docker
- Docker Compose

Verify installation:

```bash
docker --version
docker compose version
```

---

# Repository Structure

```
datalab/
├── docker-compose.yml
├── .env
├── data
│   ├── business.json
│   └── review.json
├── ddl
│   ├── 01_hive_up.sql
│   └── 02_clickhouse_up.sql
├── airflow
│   ├── dags
│   └── jobs
├── spark
└── conf
```

---

# Verify Running Services

```bash
docker compose ps
```

---

# Check MinIO Bootstrap

The `minio-init` container prepares the object storage and uploads the initial dataset.

```bash
docker compose logs minio-init
```

---

# Service Endpoints

After the platform starts, the following services are available:

| Service | URL |
|--------|-----|
| MinIO API | http://localhost:9000 |
| MinIO Console | http://localhost:9001 |
| Spark Master UI | http://localhost:8081 |
| Airflow | http://localhost:8088 |
| Superset | http://localhost:8089 |
| ClickHouse HTTP | http://localhost:8123 |

---

# Default Credentials

| Service | Username | Password |
|--------|----------|----------|
| MinIO | minioadmin | minioadmin123 |
| Airflow | admin | admin |
| Superset | admin | admin |

---

# Initialize Database Schemas

The DDL scripts are located in the `ddl` directory:

```
ddl/
├── 01_hive_up.sql
└── 02_clickhouse_up.sql
```

These scripts create the required databases and tables used by Spark jobs and Superset dashboards.

## Initialize Hive Schema

For Git Bash on Windows:

```bash
MSYS_NO_PATHCONV=1 docker compose exec hiveserver2   beeline -u jdbc:hive2://localhost:10000/default   -f /workspace/ddl/01_hive_up.sql
```

For Linux/macOS:

```bash
docker compose exec hiveserver2   beeline -u jdbc:hive2://localhost:10000/default   -f /workspace/ddl/01_hive_up.sql
```

## Initialize ClickHouse Schema

For Git Bash on Windows:

```bash
MSYS_NO_PATHCONV=1 docker compose exec -T clickhouse   clickhouse-client --multiquery < ddl/02_clickhouse_up.sql
```

For Linux/macOS:

```bash
docker compose exec -T clickhouse   clickhouse-client --multiquery < ddl/02_clickhouse_up.sql
```

---

# Data Lake Layout

```
raw/
└── yelp/
    ├── business/
    │   ├── full/
    │   └── increment/
    └── review/
        ├── full/
        └── increment/
```

Example object paths:

```
s3a://raw/yelp/business/full/business.json
s3a://raw/yelp/review/full/review.json
```

---

# Stop the Platform

```bash
docker compose down
```

---

# Reset the Environment

```bash
docker compose down -v
docker compose up -d
```

---

# License

This project uses the Yelp Open Dataset under its respective license.
