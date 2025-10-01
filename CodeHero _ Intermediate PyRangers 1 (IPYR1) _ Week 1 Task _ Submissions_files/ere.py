# loan_app.py

# Simulated databases
users_db = {}
loans_db = {}
sessions = {}

def register(username, password):
    if username in users_db:
        return "Username already exists."
    users_db[username] = {
        "password": password,
        "loans": []
    }
    return "Registration successful."

def login(username, password):
    user = users_db.get(username)
    if user and user["password"] == password:
        session_token = username + "_session"
        sessions[session_token] = username
        return f"Login successful. Session: {session_token}"
    return "Invalid credentials."

def loan_calculator(amount, duration_months, interest_rate=10):
    total_interest = (amount * interest_rate * duration_months) / (100 * 12)
    total_repayment = amount + total_interest
    monthly_payment = total_repayment / duration_months
    return round(monthly_payment, 2), round(total_repayment, 2)

def apply_loan(session_token, amount, duration_months):
    username = sessions.get(session_token)
    if not username:
        return "Invalid session. Please log in again."
    loan_id = f"loan_{len(loans_db) + 1}"
    monthly_payment, total_repayment = loan_calculator(amount, duration_months)
    loan = {
        "id": loan_id,
        "amount": amount,
        "duration": duration_months,
        "monthly_payment": monthly_payment,
        "total_repayment": total_repayment,
        "status": "Pending"
    }
    users_db[username]["loans"].append(loan)
    loans_db[loan_id] = loan
    return f"Loan application submitted. Loan ID: {loan_id}"

def view_loans(session_token):
    username = sessions.get(session_token)
    if not username:
        return "Invalid session. Please log in again."
    return users_db[username]["loans"]

# Example usage
if __name__ == "__main__":
    print(register("alice", "password123"))
    session = login("alice", "password123").split(": ")[-1]
    print(apply_loan(session, 5000, 12))
    print(view_loans(session))
