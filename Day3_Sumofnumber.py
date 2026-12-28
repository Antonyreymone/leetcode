
from unittest import result


class solution:
    def sum_of_numbers(self, num1,num2):
        return num1+num2
solution=solution()
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
result=solution.sum_of_numbers(num1,num2)
print(f"The sum of {num1} and {num2} is: {result}")