word = input("Enter word to search : ")
with open("6a1.txt", "r") as f:
    data = f.read().split()
    
c = data.count(word)
print(f"Occurences of {word} : {c}")