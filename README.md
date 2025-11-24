
---

## 🧠 What This Project Covers

### ✔ File Concepts
- **File**: Permanent storage unit.
- **File Mode**: Defines how files are accessed (`r`, `w`, `a`).
- **Text File**: Human-readable data (e.g., `.txt`).
- **Binary File**: Non-text data (images, videos).
- **File Handling**: Opening, writing, reading, and closing files.

---

## 🎯 Why Do We Need File Handling?

Variables stored in memory disappear when the program ends.  
File handling allows us to **store data permanently** so it can be accessed later.

---

## 🔍 Difference Between Modes

| Mode | Description |
|------|-------------|
| **w** | Creates or overwrites file (old data is deleted) |
| **a** | Appends data to the end of the file (old data is protected) |
| **r** | Reads from file (error if file does not exist) |

---

## 📜 What Happens When Opening a File in `"r"` Mode?

- File is opened for **reading**  
- File **must exist**, otherwise Python raises an error

---

## 🧩 Scripts Included

### **1️⃣ create_cmp142.py**
Creates `cmp142.txt` inside the `outputs/` folder and writes initial content.

### **2️⃣ save_users.py**
Takes name and age from the user and saves it to `users.txt`.

### **3️⃣ read_users.py**
Reads each saved name and age and prints them nicely.

### **4️⃣ combined_program.py**
Asks for user information, saves it, then displays all stored users.  
This program combines writing + reading.

---

## 📌 Which Mode Should Be Used for Saving Multiple Students?

Use **"a" (append)** mode  
✔ Keeps all previous records  
✔ Avoids deleting hundreds of student entries  
❌ "w" mode would erase all records each time

---

## 🛠 How to Run the Programs

Inside project folder:

```bash
cd src
python3 create_cmp142.py
python3 save_users.py
python3 read_users.py
python3 combined_program.py
