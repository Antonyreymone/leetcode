class solution:
    def sum_and_product_difference(self, n):
        n=abs(n);
        sum_of_numbers = 0
        product_of_numbers = 1      
        while n>0:
            digit = n % 10
            sum_of_numbers += digit
            product_of_numbers *= digit
            n //= 10
        return product_of_numbers - sum_of_numbers
solution=solution()
n=int(input("Enter a number:"))
result=solution.sum_and_product_difference(n)
print(f"The difference between the product and sum of the digits of {n} is: {result}")
        