class solution:
    def add_two_integers(self, a, b):
        return a + b
solution = solution()
a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))    
result = solution.add_two_integers(a, b)
print(f"The sum of {a} and {b} is: {result}")