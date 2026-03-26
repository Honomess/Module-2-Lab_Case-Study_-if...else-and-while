
# Name: Honore Messanga
# File Name: student_gpa_app.py
# Description: This program accepts student names and GPAs, then determines
# whether the student qualifies for the Dean's List or Honor Roll.

# Define the main function that contains all program logic
def main():
    # Use a while loop to repeatedly ask for student information
    while True:
        # Ask for the student's last name
        last_name = input("Enter student's last name (or ZZZ to quit): ")

        # Check if the user wants to quit the program
        if last_name.upper() == "ZZZ":
            print("Program terminated.")
            break  # Exit the while loop

        # Ask for the student's first name
        first_name = input("Enter student's first name: ")

        # Ask for the student's GPA and make sure it's a number
        try:
            gpa = float(input("Enter student's GPA: "))
        except ValueError:
            # If the user enters something invalid, print a message and continue
            print("Invalid GPA. Please enter a numeric value.\n")
            continue  # Go back to the beginning of the while loop

        # Step 2: Check GPA for Dean's List or Honor Roll
        if gpa >= 3.5:
            print(f"{first_name} {last_name} has made the Dean's List!\n")
        elif gpa >= 3.25:
            print(f"{first_name} {last_name} has made the Honor Roll!\n")
        else:
            print(f"{first_name} {last_name} does not qualify.\n")


# Run the program only if this file is executed directly
if __name__ == "__main__":
    main()