# Cloud-Based-Expense-Tracker
Serverless Expense Tracking System using AWS
# Cloud-Based Expense Tracker

## Project Introduction

The Cloud-Based Expense Tracker is a serverless web application designed to help users record and monitor their daily expenses.

It uses AWS services to store and retrieve expense information and provides a simple dashboard to view total spending and category-wise expenses.

## Problem Statement

Managing daily expenses manually can be difficult. This project provides a simple way to record expenses, organise them by category, and view spending summaries.

## AWS Architecture

The application follows this workflow:

1. The user enters expense details through the web interface.
2. The frontend sends HTTP requests to AWS API Gateway.
3. AWS Lambda processes the requests using Python.
4. Amazon DynamoDB stores and retrieves expense records.
5. The frontend displays the expense history and spending summary.

**Architecture:**

`HTML/CSS/JavaScript → API Gateway → AWS Lambda → Amazon DynamoDB`

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python
- **Cloud Platform:** Amazon Web Services (AWS)
- **Database:** Amazon DynamoDB
- **API:** Amazon API Gateway
- **Compute:** AWS Lambda

## Features

- Add expenses with amount, category, and date.
- Store expense records in DynamoDB.
- Retrieve previously recorded expenses.
- Calculate total expenses.
- Display category-wise spending.
- View expense history in a table.

## Screenshots

### Expense Tracker Dashboard

![Expense Dashboard](expense-dashboard.jpeg)

### DynamoDB Table

![DynamoDB Table](dynamodb_table.jpeg)

## Project Structure

```text
Cloud-Based-Expense-Tracker/
│
├── index.html
├── lambda_function.py
├── expense-dashboard.jpeg
└── dynamodb_table.jpeg
```

## Setup Notes

- The frontend requires an API Gateway base URL.
- Replace the placeholder `YOUR_API_GATEWAY_BASE_URL` in the JavaScript code with a configured API Gateway URL to connect to a working AWS backend.
- The Lambda function uses the DynamoDB table named `ExpensesTable`.
- AWS permissions and API Gateway routes must be configured for the application to work.

## Future Improvements

- Add user authentication.
- Add monthly expense reports.
- Include charts for spending analysis.
- Improve input validation and error handling.

## Project Status

Source code and project screenshots are included in this repository. A working AWS deployment is not currently provided.

