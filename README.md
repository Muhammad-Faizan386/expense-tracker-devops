# Expense Tracker DevOps

A small Flask API for tracking expenses, built to practice a DevOps workflow.

## What it does
- GET /health returns the app status
- GET /expenses lists expenses
- POST /expenses adds an expense

## DevOps pieces
- Dockerfile to containerize the app
- Pytest tests for the health and expense routes
- GitHub Actions CI that installs dependencies, runs the tests, and builds the Docker image on every push to main
- Terraform setup for AWS, in progress

## Run it locally
docker build -t expense-tracker .
docker run -p 5000:5000 expense-tracker

Then open http://localhost:5000/expenses

## Screenshot
![Expenses endpoint](Screenshot.png)
