
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
def cease(original_text , shift_amount , encode_decode):
    output = ""
    if encode_decode == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter in original_text:
            shifted_moved = alphabet.index(letter) + shift_amount
            output = output + alphabet[shifted_moved]


        else:
            output = output +letter


    print(f"here is your {encode_decode} :-  {output}")

should_continue=True
while should_continue:
    direction = input("Type 'encode' to Encrypt , Type 'decode' to Decrypt: \n").lower()
    text = input("Please enter the your message  \n").lower()
    shift = int(input("please enter your shift number \n  "))

    cease(original_text=text, shift_amount=shift, encode_decode=direction)

    restart = input("Type 'yes' to go again , or Type 'no' to exist the game \n").lower()
    if restart == "no":
        should_continue = False
        print("Good Bye")
        break





    restart = input("Type 'yes' to go again , or Type 'no' to exist the game \n").lower()
    if restart == 'NO':
        should_continue=False
        print("Good Bye")




