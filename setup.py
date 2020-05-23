from setuptools import setup, find_packages

setup(
    name="paycheck",
    version="0.1.0",
    description="French salary calculator",
    packages=find_packages(exclude=["tests*"]),
    include_package_data=True,
    install_requires=[
        "Jinja2>=2.10",
    ],
    extras_require={
        "pdf": ["weasyprint>=51"],
    },
    entry_points={
        "console_scripts": ["paycheck=paycheck.cli:main"],
    },
)
