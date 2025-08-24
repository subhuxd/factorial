n = int(input("enter the factorial of"))
original_n = n
factorial = 1
while n >= 1:
    factorial = factorial * n
    n = n -1
print(f"factorial of {original_n} is ",factorial)