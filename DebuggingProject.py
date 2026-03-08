class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def increaseAge(self):
        self.age += 1

    def decreaseAge(self):
        if self.age > 0:
            self.age -= 1

    def __str__(self):
        return f'Name: {self.name}, Age: {self.age}'

MyResult = Person('Talip', 4)

MyResult.decreaseAge()
MyResult.decreaseAge()
MyResult.decreaseAge()
MyResult.decreaseAge()
MyResult.decreaseAge()
MyResult.decreaseAge()

print(MyResult)