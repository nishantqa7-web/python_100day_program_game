print("Welcome to pizza stor ")
size = input("what pizza size do you want ? S,M,L:  ")
pepperoni = input("Do you want to pepperoni pizza ? Y , N := ")
extra_cheese = input("do you want to extra cheese? Y , N :=  ")
bill = 0
if size =='S':
    bill += 15

elif size == 'M':
    bill +=20

elif size == 'L':
    bill+= 25
else:
    print(" entered size is doest not exist in our menu card ")

if pepperoni == "Y":
    if size == "S":
        bill += 2
        print(f"your small pizza total price with pepperoni is {bill}")

    elif size == "M" or "L":
        bill += 3
        print(f"Final bill for pepperoni pizaa  {bill}")

    else:
        print("pepperoni is not added order")

if extra_cheese == "Y":
    bill +=1
    print(f"your final bill of your order pizza  {bill}")

else:
    print(f"your order with cheese pizza {bill}")




    if extra_cheese == "Y":
        bill += 1
        print(f"your final total bill is {bill}")
