from setuptools import setup, find_packages

setup(
    name="calculator",
    version="1.0.0",
    description="A simple calculator package",
    author="Your Name",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "calc = calculator.main:run",
        ],
    },
)
