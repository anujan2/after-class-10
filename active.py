num = int(input("Enter a decimal number: "))
original = num
binary = ""

if num == 0:
    binary = "0"
else:
    while num > 0:
        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

print("Binary of", original, "is:", binary)
