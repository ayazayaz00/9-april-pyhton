old = input("Enter word to replace :")
new = input("Enter new word :")

with open("12.txt", "r") as f:
    data = f.read()
    
replaced = data.replace(old, new)
print(replaced)
        