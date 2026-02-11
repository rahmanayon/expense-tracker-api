# Expense Tracker API

A FastAPI backend for tracking expenses, income, and budgets. Mobile-friendly with CORS enabled.

## Features

- Create, read, update, and delete expenses
- Track income and expenses separately
- Budget management
- Category-based filtering
- Date range filtering
- Summary reports with balance calculation

## API Endpoints

### Health Check
- `GET /` - API status
- `GET /health` - Health check

### Expenses
- `POST /api/expenses` - Create new expense/income
- `GET /api/expenses` - List all expenses (supports filtering)
- `GET /api/expenses/{id}` - Get specific expense
- `PUT /api/expenses/{id}` - Update expense
- `DELETE /api/expenses/{id}` - Delete expense

### Budgets
- `POST /api/budgets` - Create budget
- `GET /api/budgets` - List all budgets

### Reports
- `GET /api/summary` - Get financial summary
- `GET /api/categories` - List available categories

## Example Usage

### Create Expense
```bash
curl -X POST "https://YOUR-API-URL/api/expenses" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 50.00,
    "category": "Groceries",
    "description": "Weekly shopping",
    "date": "2024-12-02",
    "type": "expense"
  }'
```

### Get Summary
```bash
curl "https://YOUR-API-URL/api/summary"
```

## Mobile Access

The API has CORS enabled, making it accessible from mobile browsers and apps.

## Deployment

Deployed on Google Cloud Run.
