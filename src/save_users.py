# This program asks the user for their name and age, and saves it to users.txt

name = input("Enter your name: ")
age = input("Enter your age: ")

# 'a' mode appends new content without deleting old data
with open("../outputs/users.txt", "a") as f:
    f.write(name + "," + age + "\n")

print("User saved successfully!")
