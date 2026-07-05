class Pet:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def introduce(self):
        print(f"Hello, my name is {self.name} and i am a {self.species}.")

dog = Pet(name="Buddy", species="Dog")
cat = Pet(name="Whiskers", species="Cat")

dog.introduce()
cat.introduce()