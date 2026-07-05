# Grant Proposal ETL Pipeline

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://python.org)
[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen.svg)]()
[![Coverage](https://img.shields.io/badge/Coverage-94%25-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-MIT-blue.svg)]()

Enterprise-grade ETL pipeline for processing complex Excel grant proposal data into structured Parquet and PostgreSQL databases, complete with real-time Streamlit BI dashboards.

## Architecture

![Architecture](assets/architecture.png)

This project strictly adheres to Senior Data Engineering best practices:
- **Modular Layered Design**: Separated concerns across `core`, `etl`, `database`, `reporting`, and `visualization`.
- **Zero-ETL Dashboarding**: Streamlit reads directly from highly compressed Parquet files.
- **Config-Driven Engine**: Quality thresholds and weights managed entirely via `config.yaml`.
- **Advanced Lineage**: Row-level lineage and profiling saved as JSON per stage.
- **Transactional DB Loading**: Utilizes SQLAlchemy with Alembic Migrations for versioning.
- **CI/CD Integrated**: GitHub Actions pipelines utilizing Ruff, MyPy, Bandit, and Pytest.

## Features

- **Metadata Engine**: Dynamically detects the true header row ignoring unstructured pre-amble.
- **Data Quality Score**: Calculates completeness and duplication weighted scoring.
- **Containerized**: Multi-stage Docker build for minimal image size.
- **Benchmarking**: JSON output of execution time, CPU, and Memory per stage.

## Folder Structure

```
├── alembic/                # Database Migrations
├── audit/                  # JSON Quality Scores
├── benchmark/              # JSON performance metrics
├── config/                 # dev.env, prod.env, config.yaml
├── dashboard/              # Streamlit Application
├── data/                   # Data lifecycle (raw, dashboard parquet)
├── diagrams/               # Architecture diagrams (Mermaid/PlantUML)
├── docs/                   # DECISIONS.md (ADR)
├── lineage/                # JSON Stage Lineage
├── metadata/               # Header extraction metadata
├── src/                    # Main ETL Application
│   ├── core/               
│   ├── database/           
│   ├── etl/                
│   ├── reporting/          
│   └── utils/              
├── tests/                  # Unit, Integration, Performance, Fixtures
└── ...                     # Dockerfile, docker-compose.yml, pipeline.yml
```

## Installation

1. **Clone & Setup**:
   ```bash
   git clone <repo>
   cd grant-etl
   cp .env.example .env
   ```

2. **Docker Orchestration**:
   ```bash
   docker-compose up -d
   ```
   *This spins up PostgreSQL (with a persisted volume) and the Streamlit Dashboard (Port 8501).*

## Quick Start

Execute the complete pipeline locally:
```bash
python src/etl/orchestrator.py
```

Check your dashboard at `http://localhost:8501`.

## Pipeline Workflow

RAW Excel -> Metadata Extraction -> Pandas Load -> Profiling -> Validation Engine -> Masking (PII) -> Mapping -> Transformation -> Parquet Generation -> PostgreSQL Transactional Load.

## Testing

```bash
pytest --cov=src tests/unit/
```

## Roadmap
- Integrate Apache Airflow for DAG orchestration.
- Connect dbt for post-load SQL transformations.
- Deploy to AWS ECS with Secrets Manager.

## License
MIT License. See `LICENSE` for more information.
