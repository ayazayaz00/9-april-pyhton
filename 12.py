with open("12.txt", "r") as f:
    data = f.read()

pun = ".,?!"
new=""
for ch in data:
    if ch not in pun:
        new += ch
        
print(new)
    
