#Write a program which accepts marks and displays grade.

def display_grade(marks):
    if marks < 0 or marks > 100:
        print("Invalid marks")
    elif marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")


def main():
    marks = float(input("Enter marks: "))
    display_grade(marks)


if __name__ == "__main__":
    main()
