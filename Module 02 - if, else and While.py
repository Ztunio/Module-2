# ---
# Name: Zohaib Tunio
# File: Module 02 - if, Else and While.py
# Description:This app accepts student names and GPAs, then determines if each student qualifies for the Dean's List (GPA >= 3.5) or the Honor Roll (GPA >= 3.25). The program stops when the user enters 'ZZZ' as the last name.
# ---

while True:
    last_name = input("Enter the student's last name (or 'ZZZ' to quit): ")
    if last_name == 'ZZZ':
        print("Exiting program. Goodbye!")
        break  # stops the loop
    
    first_name = input("Enter the student's first name: ")
    gpa = float(input("Enter the student's GPA: "))
    
    # Determine qualification
    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.")
    else:
        print(f"{first_name} {last_name} did not qualify for either list.")
    
    print()