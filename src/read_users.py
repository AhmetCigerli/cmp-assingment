# This program reads all saved users from users.txt and displays them.

with open("../outputs/users.txt", "r") as f:
    for line in f:
        name, age = line.strip().split(",")
        print("Name:", name, "- Age:", age)
