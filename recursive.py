def sum_of_digits(n):
    if n == 0:
        return 0
    else:
        return (n % 10) + sum_of_digits(n // 10)
num = int(input("enter a number:"))
print(f"The sum of digits in {num} is {sum_of_digits(num)}") 






















# def sum(n, val=0, res=0):
#     n = abs(n)
#     res += val
#     if n == 0:
#         return res
#     return sum(n // 10, n % 10, res)

# number = int(input("enter a number:"))
# print(f"The sum of digits is: {sum(number)}")
