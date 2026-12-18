numbers = []
even = []
odd = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    num = int(input("Enter number: "))

    numbers.append(num)

    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("\nOriginal List:", numbers)
print("Even Numbers:", even)
print("Odd Numbers:", odd)