from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="quotes-recommendation",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "quotes-recommendation=main:main",
        ],
    },
    author="Your Name",
    description="A Python project for recommending quotes using AI/ML and NLP.",
)