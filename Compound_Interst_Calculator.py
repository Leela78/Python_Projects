principle=0
rate=0
time=0
while principle <=0:
    principle=float(input("Enter the principle amount: "))
    if principle <=0:
        print("Please enter a valid principle amount greater than 0.")
while rate <=0:
    rate=float(input("Enter the interest rate: "))
    if rate <=0:
        print("Please enter a valid interest rate greater than 0.")
while time <=0:
    time=float(input("Enter the time period: "))
    if time <=0:
        print("Please enter a valid time period greater than 0.")   
total=principle*(1+(rate/100))**time
print("The total amount after", time, "years is:", total)