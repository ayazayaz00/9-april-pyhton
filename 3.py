s = input("Enter a string : ")
word = s.replace(" ", "").lower()

if word == word[::-1]:
    print(f"{s} is a Palindrome")
else:
    print(f"{s} is NOT a  Palindrome") 