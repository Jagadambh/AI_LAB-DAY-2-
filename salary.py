basic = float(input("Enter basic salary: "))

ta = basic * 0.20
da = basic * 1.20
hra = basic * 0.30
gross = basic + ta + da + hra

print("TA =", ta)
print("DA =", da)
print("HRA =", hra)
print("Gross Salary =", gross)
