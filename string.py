# Program to demonstrate string methods

# Read a string from the user
text = input("Enter a string: ")

# Convert to uppercase
print("Uppercase:", text.upper())

# Convert to lowercase
print("Lowercase:", text.lower())

# Split the string
print("Split:", text.split())

# Replace a word
old = input("Enter the word to replace: ")
new = input("Enter the new word: ")
print("After Replace:", text.replace(old, new))

# Find a character or word
search = input("Enter a character or word to find: ")

position = text.find(search)

print("Position:", position)
