
import string

paragraph = input("Enter a paragraph: ")

# Step 1: Convert into lowercase
paragraph = paragraph.lower()

# Step 2: Remove punctuation
for p in string.punctuation:
    paragraph = paragraph.replace(p, "")

# Step 3: Split paragraph into words
words = paragraph.split()

# Step 4: Create dictionary and set
frequency = {}
seen = set()
duplicates = set()

# Step 5: Count word frequency
for word in words:

    if word in seen:
        duplicates.add(word)
    else:
        seen.add(word)

    frequency[word] = frequency.get(word, 0) + 1

# Step 6: Sort duplicate words
sorted_duplicates = sorted(
    duplicates,
    key=lambda word: (-frequency[word], word)
)

# Step 7: Display result
print("\nDuplicate Words in Descending Order:")

if sorted_duplicates:

    for word in sorted_duplicates:
        print(word, ":", frequency[word], "times")

else:
    print("No duplicate words found.")

print("\nTotal Duplicate Words:", len(duplicates))
