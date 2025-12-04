# 🚰 Wastewater Flow Corrector

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Docker](https://img.shields.io/badge/docker-ready-brightgreen.svg)](https://www.docker.com/)

> A spatial analysis tool for detecting and correcting sewer line flow directions in Oracle Spatial databases.

This Python tool automatically identifies and corrects sewer lines (`ATIKSU_BORU`) that are drawn in the wrong direction relative to their symbol points (`SEMBOL`). It uses Oracle Spatial for geometry processing and `shapely` for spatial logic.

## Features

-   **Spatial Matching**: Finds symbol points within a configurable buffer of sewer lines.
-   **Direction Detection**: Determines if a line is drawn backwards (Output -> Input) based on the proximity of the symbol point (which represents the Output).
-   **Automatic Correction**: Reverses the geometry of incorrect lines and saves them to a new table (`ATIKSU_BORU_REV`).
-   **Configurable**: Supports custom table names and buffer sizes via `.env`.
-   **Docker Support**: Includes Dockerfile and Compose for easy deployment.

## Prerequisites

-   Python 3.11+
-   Oracle Database
-   Oracle Instant Client (for Thick Mode connectivity)

## Installation & Usage

### Local Development

1.  **Install `uv`**:
    ```bash
    pip install uv
    ```

2.  **Install Dependencies**:
    ```bash
    uv sync
    ```

3.  **Configuration**:
    Copy `.env.example` (if available) or create `.env`:
    ```env
    DB_USER=your_user
    DB_PASSWORD=your_password
    DB_DSN=localhost:1521/service_name
    BUFFER_SIZE=2.0
    SOURCE_TABLE=ATIKSU.ATIKSU_BORU
    TARGET_TABLE=ATIKSU.ATIKSU_BORU_REV
    SYMBOL_TABLE=ATIKSU.SEMBOL
    ORACLE_CLIENT_LIB_DIR=C:\path\to\instantclient
    ```

4.  **Run**:
    ```bash
    # Using uv
    uv run python -m src.main
    
    # Or using the run script
    python run.py
    ```

### Docker

1.  **Build and Run**:
    ```bash
    docker-compose up --build
    ```

## Project Structure

-   `main.py`: Core application logic.
-   `db.py`: Database connection handling.
-   `geometry_utils.py`: Spatial geometry functions.
-   `oracle-client/`: Directory for Oracle Instant Client binaries (required for Docker build).

## 📂 Project Structure

```
.
├── src/
│   ├── __init__.py         # Package initialization
│   ├── main.py             # Core application logic
│   ├── db.py               # Database connection handling
│   └── geometry_utils.py   # Spatial geometry functions
├── oracle-client/          # Oracle Instant Client binaries
├── docs/
│   └── CONTRIBUTING.md     # Contribution guidelines
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Docker Compose configuration
├── pyproject.toml          # Project metadata and dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── .dockerignore           # Docker ignore rules
├── README.md               # This file
└── LICENSE                 # MIT License
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Baris Ariburnu**

## ⚠️ Disclaimer

This tool modifies database records. Always test on a non-production database first and ensure you have proper backups.
