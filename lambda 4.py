#lambda 4 function calculating net tax after deductions 
income = float(input("Enter your income: "))
deductions = float(input("Enter your deductions: "))
net_tax = lambda inc, ded: (inc - ded) * 0.2  # Assuming a flat tax rate of 20%
print("Your net tax is:", net_tax(income, deductions))
# net income after deductions
print("Your net income after deductions is:", income - deductions)
#lambda function calculating net tax after deductions