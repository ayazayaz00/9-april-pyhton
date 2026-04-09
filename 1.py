s = input("Enter a string: ")
vowels = "aeiouAEIOU"

vc = cc = dc = sc = 0

for ch in s:
    if ch in vowels:
        vc += 1
    elif ch.isalpha():
        cc += 1
    elif ch.isdigit():
        dc += 1
    elif ch.isspace():
        sc += 1
    
print(f"vowel = {vc}\nconsonants = {cc}\ndigit = {dc}\nspace = {sc}")
