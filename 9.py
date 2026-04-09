s = input("Enter data to apend : ")
with open("9.txt", "a") as file:
    file.write("\n" + s)
    
print("Done\n")