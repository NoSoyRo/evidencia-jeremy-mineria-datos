"""
Module to verify that all required packages and installations are completed.
"""


def check_installations() -> dict:
    """
    Verify that all required dependencies are properly installed.
    
    Returns:
        dict: Status of each package installation with details.
        Contains keys like 'all_installed', 'versions', and 'failed_packages'.
    """
    required_packages = {
        "pyspark": "3.5.0",
        "yaml": "pyyaml",
        "pandas": None,
        "numpy": None,
        "sklearn": "scikit-learn",
        "matplotlib": None,
        "seaborn": None,
        "click": None,
    }
    
    dev_packages = {
        "pytest": None,
        "pytest_cov": "pytest-cov",
        "ruff": None,
    }
    
    results = {
        "core_packages": {},
        "dev_packages": {},
        "all_installed": True,
        "python_version": None,
    }
    
    # Check Python version
    import sys
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    results["python_version"] = python_version
    
    if sys.version_info < (3, 11):
        results["all_installed"] = False
        results["python_error"] = f"Python 3.11+ required, found {python_version}"
    
    # Check core packages
    for package, import_name in required_packages.items():
        try:
            module = __import__(import_name or package)
            version = getattr(module, "__version__", "unknown")
            results["core_packages"][package] = {
                "installed": True,
                "version": version,
            }
        except ImportError:
            results["core_packages"][package] = {
                "installed": False,
                "version": None,
            }
            results["all_installed"] = False
    
    # Check dev packages
    for package, import_name in dev_packages.items():
        try:
            module = __import__(import_name or package)
            version = getattr(module, "__version__", "unknown")
            results["dev_packages"][package] = {
                "installed": True,
                "version": version,
            }
        except ImportError:
            results["dev_packages"][package] = {
                "installed": False,
                "version": None,
            }
    
    return results


def print_check_installations() -> None:
    """Print a formatted report of the installation check."""
    results = check_installations()
    
    print("\n" + "="*60)
    print("INSTALLATION CHECK REPORT")
    print("="*60)
    
    print(f"\nPython Version: {results['python_version']}")
    
    if "python_error" in results:
        print(f"⚠️  {results['python_error']}")
    
    print("\n--- Core Packages ---")
    for package, status in results["core_packages"].items():
        symbol = "✓" if status["installed"] else "✗"
        version_str = f" (v{status['version']})" if status["version"] else ""
        print(f"{symbol} {package}{version_str}")
    
    print("\n--- Dev Packages ---")
    for package, status in results["dev_packages"].items():
        symbol = "✓" if status["installed"] else "✗"
        version_str = f" (v{status['version']})" if status["version"] else ""
        print(f"{symbol} {package}{version_str}")
    
    status_symbol = "✓ ALL INSTALLED" if results["all_installed"] else "✗ SOME MISSING"
    print(f"\n{status_symbol}")
    print("="*60 + "\n")


if __name__ == "__main__":
    print_check_installations()
