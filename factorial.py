# Factorial

number = int(input("Enter A number: "))
n = 1

for i in range(1, number+1):
    n = i * (n)

print(f"Factorial for {number}!: {n}")