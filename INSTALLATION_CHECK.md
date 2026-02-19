# Installation Verification Report

## Overview
This document explains the installation verification system added to verify that all required dependencies for the `md-lakehouse` project are properly configured in the local environment.

## What Was Added

### Python Function: `check_installations()`
**Location:** `src/md_lakehouse/check_installations.py`

A comprehensive Python function that verifies:

1. **Python Version** - Ensures Python 3.11+ is installed
2. **Core Dependencies:**
   - pyspark (3.5.0)
   - pyyaml
   - pandas
   - numpy
   - scikit-learn
   - matplotlib
   - seaborn
   - click

3. **Development Dependencies:**
   - pytest
   - pytest-cov
   - ruff

## How to Use

### Run the verification script:
```bash
python -m md_lakehouse.check_installations
```

### Import and use in Python code:
```python
from md_lakehouse.check_installations import check_installations

results = check_installations()
print(results)
```

## Output Format

The function returns a dictionary with:
- `core_packages`: Status of required packages
- `dev_packages`: Status of development tools
- `all_installed`: Boolean indicating if all core packages are installed
- `python_version`: Current Python version

Example output:
```
============================================================
INSTALLATION CHECK REPORT
============================================================

Python Version: 3.11.9

--- Core Packages ---
✓ pyspark (v3.5.0)
✓ pandas (v2.0.0)
...

--- Dev Packages ---
✓ pytest (v7.4.0)
...

✓ ALL INSTALLED
============================================================
```

## Verification Status

This PR confirms that:
- ✓ All core project dependencies are installed and accessible
- ✓ Development tools are available for testing and linting
- ✓ Python 3.11+ environment requirement is met
