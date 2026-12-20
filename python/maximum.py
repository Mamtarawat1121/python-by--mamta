text = input("Enter a string: ")

# Convert to lowercase
text = text.lower()

# Create dictionary
frequency = {}

# Count characters
for char in text:

    if char != " ":

        frequency[char] = frequency.get(char, 0) + 1

# Find maximum frequency
max_frequency = max(frequency.values())

# Find most frequent characters
most_frequent = []

for char, count in frequency.items():

    if count == max_frequency:
        most_frequent.append(char)

# Display output
print("\nCharacter Frequency:", frequency)

print("Most Frequent Character(s):", most_frequent)

print("Maximum Frequency:", max_frequency)