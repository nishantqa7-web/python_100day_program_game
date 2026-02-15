import  cipher_logo
print(cipher_logo.logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

#1 function for encode
def encrypt(original_text , shift_amount):
    cipher_text = ""
    for latter in original_text:
        shifted_position = alphabet.index(latter) + shift_amount
        #shifted_position = shifted_position % len(alphabet)

        cipher_text = alphabet[shifted_position]
    print(f"Here is the your encode message :- {cipher_text}")

#encrypt(original_text=text,shift_amount=shift)

#2 Function for decode
def decrypt(original_text , shift_amount):
    cipher_text = ""
    for latter in original_text:
        shifted_position = alphabet.index(latter) - shift_amount
        shifted_position = shifted_position % len(alphabet)
        cipher_text = alphabet[shifted_position]

    print(f"here is decrypt :- {cipher_text}")

#decrypt(original_text=text , shift_amount=shift)

# Combine  function for both encode and decode

def ceaser(original_text , shift_amount , encode_decode):
    result_text = ""

    for letter in original_text:

         if encode_decode == "decode":
             shift_amount *= -1

         if letter not in alphabet:
             result_text += letter
         else:
             shifted_position = alphabet.index(letter) + shift_amount
             shifted_position %= len(alphabet)
             result_text = result_text + alphabet[shifted_position]



    print(f"here is the {encode_decode}:- {result_text}")

should_continue = True

while should_continue:

    dirtection = input("Type 'encode' to encrypt, Type 'decode' to decrypt :\n ").lower()
    text = input("Type your message \n").lower()
    shift = int(input("Type the shift number: \n"))


    ceaser(original_text=text , shift_amount=shift ,encode_decode=dirtection)

    restart = input("Type 'yes' if you want to go again , Otherwise type 'no' . \n").lower()
    if restart == 'no':
        should_continue = False
        print("Good Bye")



