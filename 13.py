with open("12.txt", "r") as f:
    data = f.read().split()

c = 0
longest=""
for i in data:
    if (len(i)>c):
        longest = i

print(f"longest word : {longest}\nlength : {len(longest)}")

    