class Student:

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks.values())

    def calculate_percentage(self):
        total = self.calculate_total()
        return total / (len(self.marks) * 100) * 100

    def calculate_result(self):
        for mark in self.marks.values():
            if mark < 35:
                return "Fail"
        return "Pass"

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if self.calculate_result() == "Fail":
            return "F"
        elif percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "E"

    def display_report(self):
        print("\n========== STUDENT REPORT ==========")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)

        print("\nSubject-wise Marks:")
        for subject, mark in self.marks.items():
            print(subject, ":", mark)

        print("\nTotal Marks:", self.calculate_total(), "/",
              len(self.marks) * 100)
        print("Percentage:", round(self.calculate_percentage(), 2), "%")
        print("Grade:", self.calculate_grade())
        print("Result:", self.calculate_result())
        print("====================================")


def get_marks():
    subjects = ["Python", "Maths", "English", "Computer", "Science"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                score = int(input("Enter " + subject + " marks: "))

                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter numbers only.")

    return marks


# Main Program

print("STUDENT MARKS AND RESULT CALCULATOR")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

student_marks = get_marks()

student = Student(name, roll_no, student_marks)

student.display_report()
