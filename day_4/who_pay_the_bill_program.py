import  random

friend = ["Nishant" ,"Gaurav" ,"Manish" , "Rohit" ,"Ankit"]

 #1.1st options
pay_bill = random.choice(friend)
print(pay_bill)

#2.2nd options

random_list = random.randint(0,5)
print(friend[random_list])