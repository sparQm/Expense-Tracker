import json
from datetime import datetime

def add_expense(pairs: dict):
    #id
    try:
        with open("expenses.json", "r") as expenses_file:
            expenses = json.load(expenses_file)
    except json.JSONDecodeError:
        expenses = []

    try:
        id = [expense["id"] for expense in expenses]
        max_id = max(id)
    except:
        max_id = max(id) if id else 0
    update_id = ["id", max_id + 1]

    #DATE
    date = datetime.now().strftime("%Y-%m-%d")
    updatedDate = ["date", date]

    #UPADTE WITH METADATA
    pairs.update([update_id, updatedDate])

    # ADD NEW EXPENSE
    expenses.append(pairs)

    #INSERTING INFO
    with open("expenses.json", "w") as expenses_file:
        json.dump(expenses, expenses_file)

    print(f"Expense added successfully (id: {max_id + 1})")

def list_expenses():
    pass
def summary_expenses():
    pass
def delete_expense():
    pass