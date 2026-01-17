#lambda function to get marks input and determine grade
marks = int(input("Enter your marks: "))
grade = lambda m: 'A' if m >= 80 else 'B' if m >= 60 else 'C' if m >= 40 else 'F'
print("Your grade is:", grade(marks))
#lambda function to get marks input and determine grade