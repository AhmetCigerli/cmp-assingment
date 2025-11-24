# Combined program: save user, then display all users

def save_user():
    name = input("Enter your name: ")
    age = input("Enter your age: ")

    with open("../outputs/users.txt", "a") as f:
        f.write(name + "," + age + "\n")

    print("User saved!\n")


def display_users():
    print("All saved users:")
    with open("../outputs/users.txt", "r") as f:
        for line in f:
            name, age = line.strip().split(",")
            print(f"Name: {name} - Age: {age}")


# Run program
save_user()
display_users()
