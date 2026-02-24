print("Palindrome Checker")

word = input("Enter a word: ")

# remove spaces & make lowercase
clean_word = word.replace(" ", "").lower()

if clean_word == clean_word[::-1]:
    print("It is a Palindrome ✅")
else:
    print("Not a Palindrome ❌")