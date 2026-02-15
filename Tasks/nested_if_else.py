height = int(input("please enter the height"))

if height >= 120:
    print(" you can ride ")
    age = int(input("please enter your age "))

    if age <= 12:
        print("you have to pay 10$")

    elif age >= 18:
        print("you have to pay 12 $")

    else:
        print("you have to 7$")
else:
    print("you can not ride")
