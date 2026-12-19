class Human:
    counter = 0
    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        Human.counter += 1
    def die(self):
        Human.counter -= 1
    def Get_age(self):
        return ("The " + self.name + "'s age is " + str(self.age))
class Student(Human):
    def __init__(self, name, age, height, weight, kelas, nomre):
        super().__init__(name, age, height, weight)
        self.kelas = kelas
        self.nomre = nomre
    def mohasebe_moadel(self):
        moadel = sum(self.nomre) / len(self.nomre)
        return moadel
daneshjoo1 = Student("Taha", 21, 180, 75, 3, [18, 19, 20])
print(daneshjoo1.name)
print(daneshjoo1.kelas)
print(daneshjoo1.Get_age())
print("Moadel:", daneshjoo1.mohasebe_moadel())
print("Tedade afrad:", Human.counter)