import random


head_tail_number = random.randint(0,100)
if head_tail_number % 2 == 0 :
    print(f"Head and number is even  {head_tail_number}")
elif head_tail_number == "even":
    print("head")
else:print(f"Tail and number is odd number {head_tail_number}")