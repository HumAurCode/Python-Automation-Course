hours=float(input("Enter Total Working Hours: "))

rate=500
overtime_rate=700

if hours>8:
    overtime=hours-8
    salary=(8*rate) + (overtime*overtime_rate)
    print("Over Time Pay Applied! Total Salary = ", salary)
else:
    salary=hours*rate
    print("Regular Pay = ", salary)    