def calculate_love_score():
    name1 = "Nishant"
    name2 = "Ritu"

    combined_name = (name1 + name2).lower()

    true_count = (
            combined_name.count('t') +
            combined_name.count('r') +
            combined_name.count('u') +
            combined_name.count('e')
    )

    # Step 3: Count LOVE letters
    love_count = (
            combined_name.count('l') +
            combined_name.count('o') +
            combined_name.count('v') +
            combined_name.count('e')
    )
    love_score = int(str(true_count) + str(love_count))

    print(love_score)
calculate_love_score()