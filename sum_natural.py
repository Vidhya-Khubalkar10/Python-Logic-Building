# Sum of Natural Numbers

number = int(input("Enter a Number: "))
n = 0

for i in range(number + 1):
    n = i + n

print(f"Sum of all Natural Numbers from {number} to 1: {n}")