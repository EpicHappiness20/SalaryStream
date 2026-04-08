import tkinter as tk
from tkinter import messagebox

employee_records = []

def calculate_logic(hourly_wage, total_hours, overtime_hours, tax_percentage):
    if overtime_hours > 0:
        overtime_rate = hourly_wage * 1.5
        overtime_pay = overtime_hours * overtime_rate
        regular_hours = total_hours - overtime_hours
        regular_pay = regular_hours * hourly_wage
    else:
        regular_pay = total_hours * hourly_wage
        overtime_pay = 0.0

    gross_salary = regular_pay + overtime_pay
    tax_amount = gross_salary * (tax_percentage / 100)
    net_salary = gross_salary - tax_amount
    
    return (regular_pay, overtime_pay, gross_salary, tax_amount, net_salary)

def process_salary():
    try:
        name = entry_name.get()
        if name == "":
            messagebox.showerror("Error", "Please enter an employee name!")
            return

        hourly_wage = float(entry_wage.get())
        total_hours = float(entry_hours.get())
        overtime_hours = float(entry_overtime.get())
        tax_percentage = float(entry_tax.get())

        if overtime_hours > total_hours:
            messagebox.showerror("Logic Error", "Overtime cannot exceed total hours!")
            return
        elif hourly_wage < 0 or total_hours < 0 or tax_percentage < 0:
            messagebox.showerror("Logic Error", "Values cannot be negative!")
            return

        reg, ot, gross, tax, net = calculate_logic(hourly_wage, total_hours, overtime_hours, tax_percentage)

        record = {
            "Name": name,
            "Net Salary": net
        }
        
        employee_records.append(record)

        result_text = (
            f"Regular Pay: ₹{reg:.2f}\n"
            f"Overtime Pay: ₹{ot:.2f}\n"
            f"Gross Salary: ₹{gross:.2f}\n"
            f"Tax Deduction: ₹{tax:.2f}\n"
            f"Net Salary: ₹{net:.2f}"
        )
        label_result.config(text=result_text)
        messagebox.showinfo("Success", f"Salary record for {name} saved to database!")

        entry_name.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for wage, hours, and tax.")

def show_database():
    if not employee_records:
        messagebox.showinfo("Database", "No records saved yet.")
        return
        
    records_display = "--- Saved Payroll Records ---\n\n"
    for emp in employee_records:
        records_display += f"Employee: {emp['Name']} | Net Salary: ₹{emp['Net Salary']:.2f}\n"
        
    messagebox.showinfo("Company Database", records_display)


app = tk.Tk()
app.title("Payroll Manager Pro")
app.geometry("400x600")
app.configure(padx=20, pady=20)

tk.Label(app, text="Employee Name:").pack(pady=2)
entry_name = tk.Entry(app)
entry_name.pack(pady=5)

tk.Label(app, text="Hourly Wage (₹):").pack(pady=2)
entry_wage = tk.Entry(app)
entry_wage.pack(pady=5)

tk.Label(app, text="Total Hours Worked:").pack(pady=2)
entry_hours = tk.Entry(app)
entry_hours.pack(pady=5)

tk.Label(app, text="Overtime Hours:").pack(pady=2)
entry_overtime = tk.Entry(app)
entry_overtime.pack(pady=5)

tk.Label(app, text="Tax Percentage (%):").pack(pady=2)
entry_tax = tk.Entry(app)
entry_tax.pack(pady=5)

btn_calculate = tk.Button(app, text="Calculate & Save Salary", command=process_salary, bg="lightgreen", font=("Arial", 10, "bold"))
btn_calculate.pack(pady=15)

btn_show_data = tk.Button(app, text="View All Saved Records", command=show_database, bg="lightblue")
btn_show_data.pack(pady=5)

label_result = tk.Label(app, text="Results will appear here.", justify="left", font=("Helvetica", 11, "bold"), pady=10)
label_result.pack(pady=10)

app.mainloop()
