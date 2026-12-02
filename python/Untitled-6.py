def find_occurrences(str1, str2):
    indices = []
    start = 0

    while True:
        index = str1.find(str2, start)

        if index == -1:
            break

        indices.append(index)
        start = index + 1

    return indices if indices else -1




str1 = input("Enter first string: ")
str2 = input("Enter second string: ")



print("Occurrences:", find_occurrences(str1, str2))