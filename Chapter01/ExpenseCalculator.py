print("----Monthly Expense Tracker----")
rent=float(input("Enter your house rent = "))
grocries=float(input("Enter groceries expense = "))
utiliies=float(input("Enter your utilities bills = "))
transport=float(input("Enter transport cost = "))

total=rent+grocries+utiliies+transport

income=float(input("\nEnter you monthly income = "))


if total>income:
    print("Warning! You are over spending")
elif total==income:
    print("you are breaking over")
else:
    savings=income-total
    print("Good job! You saved Rs.",savings)     
