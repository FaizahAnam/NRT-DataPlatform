# NRT Data Platform

Near real-time (NRT) data platform for ingesting, transforming, and serving streaming and batch data.

## Overview

This project provides a modular foundation for building NRT pipelines: source connectors, stream processing, quality checks, and curated output layers.

## Project structure

```
NRT-DataPlatform/
├── config/           # Environment and pipeline configuration
├── pipelines/        # Pipeline definitions and orchestration
├── src/nrt/          # Core library code
│   ├── connectors/   # Source and sink connectors
│   ├── processing/   # Transformations and enrichment
│   └── quality/      # Data quality checks
├── tests/            # Unit and integration tests
└── scripts/          # Utility and bootstrap scripts
```

## Getting started

### Prerequisites

- Python 3.9+
- [uv](https://docs.astral.sh/uv/) or pip

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Run tests

```bash
pytest
```

### Configuration

Copy the example config and adjust for your environment:

```bash
cp config/config.example.yaml config/config.yaml
```

## Development

- Add new connectors under `src/nrt/connectors/`
- Define pipelines under `pipelines/`
- Keep secrets out of version control; use environment variables or a local `config/config.yaml`

## License

MIT
