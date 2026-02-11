from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, date
import json
import os

app = FastAPI(title="Expense Tracker API", version="1.0.0")

# CORS middleware for mobile access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class Expense(BaseModel):
    id: Optional[int] = None
    amount: float
    category: str
    description: str
    date: str
    type: str = "expense"  # expense or income

class Budget(BaseModel):
    category: str
    amount: float
    period: str = "monthly"

class ExpenseSummary(BaseModel):
    total_expenses: float
    total_income: float
    balance: float
    by_category: dict

# In-memory storage (replace with database in production)
expenses_db = []
budgets_db = []
expense_counter = 1

@app.get("/")
def read_root():
    return {"message": "Expense Tracker API", "status": "running", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Expense endpoints
@app.post("/api/expenses", response_model=Expense)
def create_expense(expense: Expense):
    global expense_counter
    expense.id = expense_counter
    expense_counter += 1
    expenses_db.append(expense.dict())
    return expense

@app.get("/api/expenses", response_model=List[Expense])
def get_expenses(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None
):
    filtered = expenses_db.copy()
    
    if category:
        filtered = [e for e in filtered if e.get('category') == category]
    
    if start_date:
        filtered = [e for e in filtered if e.get('date', '') >= start_date]
    
    if end_date:
        filtered = [e for e in filtered if e.get('date', '') <= end_date]
    
    return filtered

@app.get("/api/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    for expense in expenses_db:
        if expense.get('id') == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")

@app.put("/api/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, updated_expense: Expense):
    for i, expense in enumerate(expenses_db):
        if expense.get('id') == expense_id:
            updated_expense.id = expense_id
            expenses_db[i] = updated_expense.dict()
            return updated_expense
    raise HTTPException(status_code=404, detail="Expense not found")

@app.delete("/api/expenses/{expense_id}")
def delete_expense(expense_id: int):
    global expenses_db
    for i, expense in enumerate(expenses_db):
        if expense.get('id') == expense_id:
            expenses_db.pop(i)
            return {"message": "Expense deleted successfully"}
    raise HTTPException(status_code=404, detail="Expense not found")

# Budget endpoints
@app.post("/api/budgets", response_model=Budget)
def create_budget(budget: Budget):
    budgets_db.append(budget.dict())
    return budget

@app.get("/api/budgets", response_model=List[Budget])
def get_budgets():
    return budgets_db

# Summary endpoint
@app.get("/api/summary", response_model=ExpenseSummary)
def get_summary(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    filtered = expenses_db.copy()
    
    if start_date:
        filtered = [e for e in filtered if e.get('date', '') >= start_date]
    
    if end_date:
        filtered = [e for e in filtered if e.get('date', '') <= end_date]
    
    total_expenses = sum(e.get('amount', 0) for e in filtered if e.get('type') == 'expense')
    total_income = sum(e.get('amount', 0) for e in filtered if e.get('type') == 'income')
    
    # Group by category
    by_category = {}
    for e in filtered:
        cat = e.get('category', 'Other')
        if cat not in by_category:
            by_category[cat] = 0
        by_category[cat] += e.get('amount', 0)
    
    return {
        "total_expenses": total_expenses,
        "total_income": total_income,
        "balance": total_income - total_expenses,
        "by_category": by_category
    }

# Categories endpoint
@app.get("/api/categories")
def get_categories():
    return {
        "categories": [
            "Groceries", "Utilities", "Dining", "Entertainment",
            "Transportation", "Healthcare", "Shopping", "Education",
            "Bills", "Investment", "Salary", "Other"
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
