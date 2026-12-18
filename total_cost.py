n = int(input("Enter number of items: "))

if n < 10:
    cost = n * 12
elif n < 100:
    cost = n * 10
else:
    cost = n * 7

print("Total cost = $", cost)
