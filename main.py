"""Department-based scholarship calculator (educational example)."""


def read_number(prompt, minimum=None):
    while True:
        try:
            value = float(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def main():
    department = input("Enter your department (Science/Arts): ").strip().casefold()
    gpa = read_number("Enter your GPA (0 to 4): ", 0)
    fees = read_number("Enter your fees: ", 0)

    if gpa > 4:
        print("GPA must not exceed 4.0 for this calculator.")
        return

    scholarship = 150000
    print(f"Total scholarship available: {scholarship}")

    if department == "science":
        if gpa >= 3.8:
            total_fees = 500
            print("Congratulations! You qualify for the top Science scholarship.")
        elif gpa >= 3.5:
            total_fees = max(0, fees - scholarship)
            print("You qualify for the partial Science scholarship.")
        else:
            print("Sorry, you are not eligible for the Science scholarship.")
            return

    elif department == "arts":
        if gpa >= 3.9:
            total_fees = 300
            print("Congratulations! You qualify for the top Arts scholarship.")
        elif gpa >= 3.6:
            total_fees = max(0, fees - scholarship)
            print("You qualify for the partial Arts scholarship.")
        else:
            print("Sorry, you are not eligible for the Arts scholarship.")
            return

    else:
        print("Department not eligible for this scholarship calculator.")
        return

    print(f"Total fees after scholarship: {total_fees:.2f}")


if __name__ == "__main__":
    main()
