def get_date_range():
    while True:
        from_date = input("Enterthe FROM date (mm/dd/yyyy):")
        to_date = input("Enter the TO date (mm/dd/yyyy):")
        if len(from_date) == 10 and len(to_date) == 10:
            return from_date, to_date
        else:
            print("Please enter both dates in mm/dd/yyyyformat.")
employees = [] 
while True:
    from_date, to_date = get_date_range()
    name = input("Enter employee name:")
    hours_worked = float(input("Enter hours worked:"))
    hourly_rate =float(input("Enter hourly rate:")) 
    income_tax_rate = float(input("Enter income tax rate (as decimal):")) 
    employee = {
        "from_date": from_date,
        "to_date": to_date,
        "name": name,
        "hours_worked": hours_worked,
        "hourly_rate": hourly_rate,
        "income_tax_rate": income_tax_rate 
    } 
    employees.append(employee)
    another = input("Add another employee? (y/n):")
    if another.lower() != 'y':
        break 

def display_results(employees):
    total_gross_pay = 0 
    total_income_tax = 0 
    total_net_pay = 0 
    print("\nPAYROLL INFORMATION") 
    print("-" * 40)
    for emp in employees:
        gross_pay = emp["hours_worked"] * emp["hourly_rate"]
        income_tax = gross_pay * emp["income_tax_rate"]
        net_pay = gross_pay - income_tax 
        total_gross_pay += gross_pay
        total_income_tax += income_tax
        total_net_pay += net_pay
        print(f"Employee: {emp['name']}")
        print(f"From:{emp['from_date']} To: {emp['to_date']}") 
        print(f"hours Worked: {emp['hour_worked']}")
        print(f"Hourly Rate: ${emp['hourly_rate']:.2f}") 
        print(f"Gross Pay: ${gross_pay:.2f}")
        print(f"Income Tax: ${income_tax:.2f}")
        print(f"Net Pay: ${net_pay:.2f}")
        print("-" * 40)
        print("TOTALS") 
        print(f"Total Gross Pay: ${total_gross_pay:.2f}")
        print(f"Total Income Tax: ${total_income_tax:.2f}")
        print(f"Total Net Pay:${total_net_pay:2f}")
        employees = []
        while True: 
            from_date, to_date = get_date_range()
            name = input("Enter employee name:") 
            hours_worked = float(input("Enter hours worked:"))
            hourly_rate = float(input("Enter hourly rate:"))
            income_tax_rate = float(input("Enter income tax rate:"))
            employee = {
                "from_date": from_date,
                "to_date": to_date,
                "name": name,
                "hours_worked": hours_worked,
                "hourly_rate": hourly_rate,
                "income_tax_rate":income_tax_rate,
            }
            employees.append(employee)
            another = input("Add another employee? (y/n):") 
            if another.lower() !='y':  
              break 

            display_results(employees) 
         
        