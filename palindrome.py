 Palindrome
word = input("Enter a word: ").lower()
rev = word[::-1]
if word == rev:
    print("palindrome")
else:
    print("not palindrome")
