print("welcome to tips calculater")
bill =  float(input("what is the total bill ?"))
tips = int(input("what Percentage tips would like to give ?  10 20 30 50 "))
people = int(input("How many people to split the bill"))
tip_as_percentage = tips /100
total_tips_amount = bill * tip_as_percentage
print(total_tips_amount)
total_bill = bill + total_tips_amount
bill_per_person =  total_bill / people
print(round(bill_per_person,2))



