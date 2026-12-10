class Transport:
    def __init__(self, name):
        self.name = name

    def move(self):
        return "Общее действие"


class Car(Transport):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def move(self):
        return "Едет на моторе"


class Bicycle(Transport):
    def move(self):
        return "Едет от педалей"


first = Car("Авто 5", "синяя")
second = Bicycle("Велосипед 5")

for transport in (first, second):
    print(transport.name, transport.move())

print(first.color)
