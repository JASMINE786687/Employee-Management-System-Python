from database import connect_db
import re

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def add_employee(emp_id, name, email, department, salary):
    if not is_valid_email(email):
        print("❌ Invalid email format")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
            (emp_id, name, email, department, salary)
        )
        conn.commit()
        print("✅ Employee added successfully")
    except Exception as e:
        print("❌ Error:", e)
    finally:
        conn.close()

def view_employees():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def update_employee(emp_id, salary):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE employees SET salary=? WHERE emp_id=?",
        (salary, emp_id)
    )
    conn.commit()
    conn.close()
    print("✅ Employee updated")

def delete_employee(emp_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE emp_id=?", (emp_id,))
    conn.commit()
    conn.close()
    print("✅ Employee deleted")
