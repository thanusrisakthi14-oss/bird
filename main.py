class Bird:
    def __init__(self, color, eye_color):
        self.color = color
        self.eye_color = eye_color

    def dis1(self):
        print(f"Color: {self.color}")

    def dis2(self):
        print(f"Eye Color: {self.eye_color}")


class Parrot(Bird):
    def __init__(self, color, eye_color, name):
        super().__init__(color, eye_color)
        self.name = name


ob = Parrot("Green", "Yellow", "Mithu")

ob.dis1()
ob.dis2()