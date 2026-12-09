print ("============================")
print ("     EMPLOYEE ID CARD       ")
print ("============================")
print ("Name:       Lt Himanshu Sahu")
print ("Department : ILMS")
print ("Employee ID :   1097         ")
print ("=============================")

leave_balance = 30

leave = int(input ("Number of days of leave : "))

if leave > leave_balance:
    print ("Leave asked is more than leave balance. Please check your leave balance.")

else:  
    print ("Pending leave balance : ", leave_balance-leave)

leave_balance = leave_balance - leave




