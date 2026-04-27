num = int(input("Enter your number: "))

n = num
while n > 1 and n % 8 == 0:
    n //= 8

if n == 1 and num > 0:
    print(f"Yes {num} is the power of 8")
else:
    print(f"No {num} is not the power of 8")
