class Parrot:
    species = "Berd"
    def __init__(self, name, age):
        self.name = name
        self.age = age

obj1=Parrot("Kuekue", 239)
obj2=Parrot("Lallu", 3.141592653589793)

print(obj1.species)
print(obj1.name)
print(obj1.age)
print(obj2.name)
print(obj2.age)
