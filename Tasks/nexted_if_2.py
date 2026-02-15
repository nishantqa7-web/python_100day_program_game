height = int(input("what is your height := "))
bill = 0

if height >= 120:
    print("you can ride ")

    age = int(input("what is your age:=  "))

    if age <= 12:
        bill = 5
        print(f"you will pay {bill}$")

    elif age >=18:
        bill = 10
        print(f"yor will pay {bill}")

    else:
        bill = 15
        print(f"you will have to pay {bill}")

    want_to_photo = input("Do you want to photo ?  Type Y FOR YES , N for No  your answer is :-  ")

    if want_to_photo =="Y":
        bill += 3
        print(f"your final bill is with photo:-  {bill} ")

    else:
        print(f"your bill without photo {bill} ")

else:
    print("you need to grow up buddy ")
