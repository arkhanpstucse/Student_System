# storage.py

FILE_NAME = "students.csv"

def load_records():
    """Loads records from the CSV file into a list of dictionaries."""
    students = []
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                name, roll, email, dept = line.strip().split(",")
                students.append({
                    "name": name,
                    "roll": roll,
                    "email": email,
                    "dept": dept
                })
    except FileNotFoundError:
        # It's okay if the file doesn't exist yet
        pass
    return students

def save_records(students):
    """Saves the current list of students to the CSV file."""
    with open(FILE_NAME, "w") as f:
        for s in students:
            f.write(f"{s['name']},{s['roll']},{s['email']},{s['dept']}\n")