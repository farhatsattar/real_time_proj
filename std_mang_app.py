student_grades:dict = {}

def add_student_grade(student_name: str, grade: float) -> None:

    """Adds a student's grade to the dictionary."""
    student_grades[student_name] = grade
    print(f"Added grade {grade} for student {student_name}.")


def update_student_grade(student_name: str, grade: float) -> None:

    """Updates a student's grade in the dictionary."""
    if student_name  in student_grades:
        student_grades[student_name] = grade
        print(f"Updated grade for student {student_name} to {grade}.")
    else:
        print(f"Student {student_name} not found.")

def delete_student_grade(student_name: str) -> None:
    """Deletes a student's grade from the dictionary."""
    if student_name in student_grades:
        del student_grades[student_name]
        print(f"Deleted grade for student {student_name}.")
    else:
        print(f"Student {student_name} not found.")
def display_student_grades() -> None:
    """Displays all student grades."""  
    if student_grades:
        print("Student Grades:")
        for student, grade in student_grades.items():
            print(f"{student}: {grade}")
    else:
        print("No student grades available.")

def main() -> None:
    """Main function to run the student grades management application."""
    print("Welcome to the Student Grades Management Application!")
    while True:
        print("\nOptions:")
        print("1. Add Student Grade")
        print("2. Update Student Grade")
        print("3. Delete Student Grade")
        print("4. Display Student Grades")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        if choice == '1':
            name = input("Enter student name: ")
            grade = float(input("Enter student grade: "))
            add_student_grade(name, grade)
        elif choice == '2':
            name = input("Enter student name: ")
            grade = float(input("Enter new student grade: "))
            update_student_grade(name, grade)
        elif choice == '3':
            name = input("Enter student name to delete: ")
            delete_student_grade(name)
        elif choice == '4':
            display_student_grades()
        elif choice == '5':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()