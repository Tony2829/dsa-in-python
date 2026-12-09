n = input("Enter the number: ")

num = int(n)

total = 0
while num > 0:
    last_digit = num % 10
    total += last_digit ** len(n)
    num //= 10

if total == int(n):
    print("Armstrong number")
else:
    print("Not Armstrong number")
