# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-07-05
### Added
- Initial Release of the Grant Proposal ETL Pipeline.
- Modular ETL structure (Cleaning, Validation, Masking, Mapping, Transformation).
- Data Quality Score engine (Completeness, Duplication, Validity).
- Enterprise Data Lineage tracking and Benchmark capture in JSON.
- Multi-stage Dockerfile and docker-compose orchestration.
- Streamlit-based Dashboard reading directly from Parquet files.
- Alembic database migration setup.
- GitHub Actions CI/CD Pipeline (Lint, Type Check, Test, Coverage, Security).
