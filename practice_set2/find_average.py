num1 = float(input("Enter first number :"))
num2 = float(input("Enter second number :"))
num3 = float(input("Enter third number :"))
average =(num1+num2+num3)/3
print("Average of nums are :", format((num1+num2+num3)/3,".2f"))
print(f"Average of nums are : {average: .2f}")
print("Average of nums are :", round((num1+num2+num3)/3,3))