# Count Digits

number = int(input("Enter a Number: "))
c = 0
while not number == 0:
    number = number // 10
    c = c + 1

print(c)