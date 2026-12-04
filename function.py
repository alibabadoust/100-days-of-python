def calculate_love_score(name1, name2):
    true_count = 0
    love_count = 0

    combined_names = (name1 + name2).upper()

    for letter in "TRUE":
        for char in combined_names:
            if char == letter:
                true_count += 1

    for letter in "LOVE":
        for char in combined_names:
            if char == letter:
                love_count += 1

    score = int(str(true_count) + str(love_count))

    print(f"Your love score is {score}")