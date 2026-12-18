credits = int(input("Enter number of credits: "))

if credits <= 23:
    print("Freshman")
elif credits <= 53:
    print("Sophomore")
elif credits <= 83:
    print("Junior")
else:
    print("Senior")
