# print ("============================")
# print ("     EMPLOYEE ID CARD       ")
# print ("============================")
# print ("Name :       Lt Himanshu Sahu")
# print ("Department : ILMS")
# print ("Employee ID :   1097")
# print ("=============================")

##############################################################################
# leave_balance = 30

# leave = int(input ("Number of days of leave : "))

# if leave > leave_balance:
#     print ("Leave asked is more than leave balance. Please check your leave balance.")

# else:
#     print ("Pending leave balance : ", leave_balance-leave)

# leave_balance = leave_balance - leave
##############################################################################

# name = str(input("Enter your name: ")).strip().title()
# year = int(input("Enter your year: "))

# age = 2026 - year

# print (f"Hello {name.split()[0]}, your age in 2026 is {age} years.")
##############################################################################

# x = input("Enter the number from 1-3\n")
# match x:
#     case "1":
#         print ("One")

#     case "2":
#         print ("Two")

#     case "3":
#         print ("Three")

#     case "other":
#         print ("Other Script")

#     case _:
#         print("Default script")

##############################################################################

# total = 0

# for month in range(1,4):
#     pay = float(input(f"Pay for month {month}? "))
#     total += pay

# print (f"Quarter total pay: ${total:,.2f}")

##############################################################################

x = [23,56,7,12,5,10]

highest = second_highest = None

for i in x:
    if highest is None or i > highest:
        second_highest = highest
        highest = i

    elif i!= highest and (second_highest is None or i > second_highest):
        second_highest = i

else:
    print(second_highest)


###################################################################################

y = [32,12,32,122,43,43,12]
new = []

for i in y:
    if i not in new:
        new.append(i)

print (new)

###################################################################################
rank = ("Lt", "Himanshu", "Sahu", [1,2,3])
title, first_name, last_name = rank
print(last_name)