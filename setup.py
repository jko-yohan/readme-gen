from setuptools import setup, find_packages
setup(
    name="readme-gen-cli", version="1.0.0",
    description="Auto-generate README.md from project structure",
    long_description=open("README.md").read(), long_description_content_type="text/markdown",
    author="jko-yohan", url="https://github.com/jko-yohan/readme-gen",
    packages=find_packages(), entry_points={"console_scripts": ["readme-gen=readme_gen.cli:main"]},
    python_requires=">=3.7", license="MIT",
)
