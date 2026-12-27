# Multiplication Table

number = int(input("""What Multiplication Table do you want to see? 
Enter a number: """))

for i in range(1, 11):
    n = number * i
    print(f"{number} x {i} = {n}")