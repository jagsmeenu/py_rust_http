"""
Setup script for local Python package installation
"""
from setuptools import setup, find_packages

setup(
    name="rust-http-parallel-client",
    version="0.1.0",
    description="High-performance parallel HTTP client with Rust backend",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(include=["python", "python.*"]),
    package_dir={"": "."},
    python_requires=">=3.8",
    install_requires=[
        "flask>=2.0.0",
        # Rust extension will be built separately with maturin
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ]
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Rust",
    ],
)
