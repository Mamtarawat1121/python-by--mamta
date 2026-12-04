def letter_frequency():
    sentence = input("Enter a sentence: ")

    frequency = {}

    for char in sentence:
        if char.isalpha():
            if char in frequency:
                frequency[char] += 1
            else:
                frequency[char] = 1

    print("Frequency of each letter:")
    for letter, count in frequency.items():
        print(letter, ":", count)


letter_frequency()