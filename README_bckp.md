# MVP Data Platform (Spark + Airflow + MinIO + Hive + ClickHouse + Superset)

This repository contains a **local MVP data platform environment** built
with Docker Compose.

The platform demonstrates an end-to-end data pipeline:

S3 (MinIO) → Spark → Hive → ClickHouse → Superset

The environment includes:

-   MinIO --- S3-compatible object storage
-   Spark Standalone Cluster
-   Hive Metastore
-   ClickHouse --- analytical database
-   Airflow --- workflow orchestration
-   Superset --- BI dashboards

The platform processes a subset of the **Yelp Open Dataset**.

------------------------------------------------------------------------

# Architecture

Yelp Dataset → MinIO (S3) → Spark → Hive → ClickHouse → Superset

------------------------------------------------------------------------

# Prerequisites

Install:

-   Docker
-   Docker Compose

Verify installation:

docker --version docker compose version

------------------------------------------------------------------------

# Dataset

This project uses the **Yelp Open Dataset**.

Download the dataset from:

https://business.yelp.com/data/resources/open-dataset/

From the dataset you need at least the following files:

business.json\
review.json

Create a directory named `data` in the repository root and place the
files there:

data/ business.json review.json

Example repository structure:

```
datalab/
├── docker-compose.yml
├── .env
├── data
│ ├── business.json
│ └── review.json
├── ddl
│ ├── 01_hive_up.sql
│ └── 02_clickhouse_up.sql
├── airflow
│ ├── dags
│ └── jobs
├── spark
└── conf
```

These files will be automatically uploaded to MinIO during platform
bootstrap.

------------------------------------------------------------------------

# Start the Platform

Start the full data platform stack:
```bash
docker compose up -d
```

------------------------------------------------------------------------

# Verify Running Services
```bash
docker compose ps
```
------------------------------------------------------------------------

# Check MinIO Bootstrap
```bash
docker compose logs minio-init
```
------------------------------------------------------------------------

# Service Endpoints

After the platform starts, the following services are available:

| Service | URL |
|--------|-----|
| MinIO API | http://localhost:9000 |
| MinIO Console | http://localhost:9001 |
| Spark Master UI | http://localhost:8081 |
| Airflow | http://localhost:8080 |
| Superset | http://localhost:8088 |
| ClickHouse HTTP | http://localhost:8123 |

------------------------------------------------------------------------

# Default Credentials

| Service | Username | Password |
|--------|----------|----------|
| MinIO | minioadmin | minioadmin123 |
| Airflow | admin | admin |
| Superset | admin | admin |

------------------------------------------------------------------------

# Data Lake Layout

```
raw/
└── yelp/
├── business/
│ ├── full/
│ └── increment/
├── review/
│ ├── full/
│ └── increment/
```

Example paths:

s3a://raw/yelp/business/full/business.json\
s3a://raw/yelp/review/full/review.json

------------------------------------------------------------------------

# Stop the Platform

docker compose down

------------------------------------------------------------------------

# Reset the Environment

docker compose down -v docker compose up -d

------------------------------------------------------------------------

# Project Goal

This repository demonstrates a **production-like local data platform
architecture** using open-source components:

-   Object storage data lake
-   Distributed processing with Spark
-   Metadata management with Hive
-   Analytical serving with ClickHouse
-   Workflow orchestration with Airflow
-   BI visualization with Superset

------------------------------------------------------------------------

# License

This project uses the Yelp Open Dataset under its respective license.
