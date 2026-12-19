paragraph = input("Enter a paragraph: ")

# Convert paragraph into lowercase
paragraph = paragraph.lower()

# Split paragraph into words
words = paragraph.split()

# Create empty sets and dictionary
seen = set()
duplicates = set()
frequency = {}

# Check every word
for word in words:

    if word in seen:
        duplicates.add(word)

    else:
        seen.add(word)

    frequency[word] = frequency.get(word, 0) + 1

# Display duplicate words
print("\nDuplicate Words:")

if duplicates:
    for word in sorted(duplicates):
        print(word, ":", frequency[word], "times")
else:
    print("No duplicate words found.")

print("\nTotal Duplicate Words:", len(duplicates))