# This program creates a text file named cmp142.txt and writes content inside it.

# 'w' mode creates the file or overwrites if it exists
with open("../outputs/cmp142.txt", "w") as file:
    file.write("This is CMP142 assignment file.\n")

print("cmp142.txt created successfully!")
