# Open the file and read it
with open("DOB.txt", "r") as file:
    lines = list(file.readlines())


print("\n Name")

for name in lines:
    name = " ".join(name.split(" ")[:2]) # Extract name and surname
    print(name)

print("\n Birthday")

for birthday in lines:
    birthday = " ".join(birthday.split()[2:]) # Extract DOB
    print(birthday)
