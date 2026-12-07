#Ask for the amount, the yearly interest rate and the number of years. Print the simple interest(P*R*T / 100)

#amount deposited : 50000
#Interest rate per year : 7.5
#Time(Years):3

amount = float(input("Enter your amount: "))
interest = float(input("Enter your interest: "))
time = float(input("Enter your time: "))

SI = (amount * interest * time)/100
print ("Simple interest is RS.",SI)

TA = amount + SI
print("Total amount is RS.",TA)