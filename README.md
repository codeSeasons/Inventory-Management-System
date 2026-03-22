### Inventory Management System

A barebones Flask app with REST API and a CLI tool

### Featuring

Product search using OpenFoodFacts API
CRUD operations for inventory
CLI interface for user interaction
Basic unit testing with pytest

### Setup

Install dependencies

'''This is one way'''
python3 -m venv venv
source venv/bin/activate
pip install Flask requests pytest

Run the app with 'flask --app app run --debug'
Run the CLI with 'python3 cli.py'
To run test file 'pytest'