with open("15.txt", "r") as f:
    data = f.read()
    
print(data)
vowels = "aeiouAEIOU"
count = 0

for ch in data:
    if ch in vowels:
        count += 1
        
print(f"Vowels : {count}")
