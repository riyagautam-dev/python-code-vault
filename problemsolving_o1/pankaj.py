class Student:
  def __init__(self, name, mark1, mark2, mark3):
    self.name = name
    self.marks = [mark1, mark2, mark3]

  def print_average(self):
    average = sum(self.marks) / len(self.marks)
    print(f"Student: {self.name} | Average Marks: {average:.2f}")


# --- Example Usage ---
student1 = Student("Aarav", 85, 90, 88)
student1.print_average()
