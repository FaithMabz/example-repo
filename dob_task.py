# write a program that reads data from the text file DOB.txt and prints it out in two different sections for names and another for birthdates
with open("DOB.txt", "r") as file:
    lines = file.readlines()

names = []
birthdates = []

for line in lines:
    parts = line.split()
    names.append(parts[0] + " " + parts[1])
    birthdates.append(" ".join(parts[2:]))

print("Name")
for name in names:
    print(name)

print("\nBirthdate")
for birthdate in birthdates:
    print(birthdate)