with open("6a1.txt", "r") as f:
    data = f.read()

lines = data.split("\n")
words = data.split()

print(f"Lines : {lines} \nWords : {words} \nCharachters : {len(data)}")
print(f"Lines : {len(lines)} \nWords : {len(words)} \nCharachters : {len(data)}")