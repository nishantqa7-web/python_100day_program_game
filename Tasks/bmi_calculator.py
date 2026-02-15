height = float(input("Please enter your height  :-  "))
weight = float(input("please enter your weight :-  "))

bmi = weight / (height ** 2)
print(f"your bmi is : {bmi:.2f}")
if bmi <= 18.5:
    print("you are underweight")

elif 18.5 <= bmi < 25:
    print("You are a normal weight person")
elif 25 <= bmi < 30:
    print("You are overweight")

else:
    print("You are obese ")






