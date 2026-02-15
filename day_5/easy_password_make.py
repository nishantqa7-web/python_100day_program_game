import random

letters = ['a','b','c','d','f','q','w','e','r','t','y','u','i','o','p','s','g','h','j','k','l','z','x','v','n','m']
symbols = ['@','#','$','%','&','*']
numbers = ['0','1','2','3','4','5','6','7','8','9']

print("welcome to the pypassword Generator ")
nr_letters = int(input("how many letters Would you like in your password\n"))
nr_symbols = int(input("how many symbols Would you like in your password\n"))
nr_numbers = int(input("how many number Would you like in your password\n"))

password_list = []
for char in range(0,nr_letters):
    password_list += random.choice(letters)

for symbol in range(0,nr_symbols):
    password_list += random.choice(symbols)

for num in range(0,nr_numbers):
    password_list += random.choice(numbers)
print(password_list)
random.shuffle(password_list)
print(password_list)

passowrd = ''
for char in password_list:
    passowrd += char
print(passowrd)
