# Contributing to Sewer Line Direction Correction

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Getting Started

1.  Fork the repository
2.  Clone your fork: `git clone https://github.com/barisariburnu/wastewater-flow-corrector`
3.  Create a feature branch: `git checkout -b feature/your-feature-name`
4.  Make your changes
5.  Test your changes locally
6.  Commit your changes: `git commit -m "Add your feature"`
7.  Push to your fork: `git push origin feature/your-feature-name`
8.  Open a Pull Request

## Development Setup

1.  Install Python 3.11+
2.  Install `uv`: `pip install uv`
3.  Install dependencies: `uv sync`
4.  Copy `.env.example` to `.env` and configure

## Code Style

-   Follow PEP 8 guidelines
-   Use meaningful variable and function names
-   Add comments for complex logic
-   Keep functions focused and concise

## Testing

Before submitting a PR:
-   Test with a local database if possible
-   Verify Docker build works: `docker-compose up --build`
-   Ensure no linting errors

## Reporting Issues

When reporting issues, please include:
-   Python version
-   Oracle Database version
-   Error messages or logs
-   Steps to reproduce

## Questions?

Feel free to open an issue for questions or discussions.
