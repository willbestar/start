class Student:
    def __init__(self, name, age,GPA ,major, is_on_probation):
        self.name = name
        self.age = age
        self.GPA = GPA
        self.major = major
        self.is_on_probation = is_on_probation

    def on_honor_roll(self):
        if self.GPA >= 3.5:
            return True
        else:
            return False