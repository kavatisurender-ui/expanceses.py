from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="Expense Tracker API")

# Data ikkada store avuthundi (server restart chesthe clear avuthundi)
expenses = []
next_id = 1

# User pampalsina data format
class Expense(BaseModel):
    date: date
    category: str
    note: str
    amount: float

# Home check
@app.get("/")
def home():
    return {"message": "Expense Tracker Backend Running"}

# Add expense
@app.post("/expenses")
def add_expense(expense: Expense):
    global next_id
    new_expense = {
        "id": next_id,
        "date": str(expense.date),
        "category": expense.category,
        "note": expense.note,
        "amount": expense.amount
    }
    expenses.append(new_expense)
    next_id += 1
    return {"message": "Expense added successfully", "data": new_expense}

# View all expenses
@app.get("/expenses")
def get_expenses():
    return expenses

# Total kharchu
@app.get("/expenses/total")
def get_total():
    total = sum(e["amount"] for e in expenses)
    return {"total": total, "count": len(expenses)}

# Category wise total
@app.get("/expenses/category")
def category_wise():
    result = {}
    for e in expenses:
        result[e["category"]] = result.get(e["category"], 0) + e["amount"]
    return result

# Delete expense by id
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for e in expenses:
        if e["id"] == expense_id:
            expenses.remove(e)
            return {"message": "Expense deleted successfully"}
    return {"message": "Expense not found"}