# logic.py

def is_duplicate(roll, students):
    return any(s['roll'] == str(roll) for s in students)

def validate_input(prompt, error_msg, check_type=str):
    """Ensures input is not empty and matches the required type."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Error: Input cannot be empty.")
            continue
        if check_type == int:
            if not value.isdigit():
                print(f"Error: {error_msg}")
                continue
        return value

def search_students(students, query):
    """Search by name or email (Partial match)."""
    query = query.lower()
    return [s for s in students if query in s['name'].lower() or query in s['email'].lower()]