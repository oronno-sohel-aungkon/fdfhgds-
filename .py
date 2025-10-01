

class Dog:
    def __init__(self, name, breed, age=0):
        self.name = name
        self.breed = breed
        self.age = age

    def info(self):
        return f"{self.name} is a {self.breed}, age {self.age}"

class DogBreedGroup:
    def __init__(self, group_name, dogs=None):
        self.group_name = group_name
        self.dogs = dogs or []

    def add(self, dog):
        self.dogs.append(dog)

    def list_info(self):
        lines = [f"Group: {self.group_name}"]
        for d in self.dogs:
            lines.append(f" - {d.info()}")
        return "\n".join(lines)

def main():
    print("Dog Breed (Object-Oriented Programming) - One-file demo\n")

    # sample data
    lab = Dog("Buddy", "Labrador Retriever", 3)
    beagle = Dog("Luna", "Beagle", 2)
    husky = Dog("Nova", "Siberian Husky", 4)

    group = DogBreedGroup("Popular Breeds", [lab, beagle, husky])

    # display
    print(group.list_info())
    print("\nGoal:")
    print("This activity aims to help you understand the concept of Python classes, objects,")
    print("and how to model real-world entities (dogs) with simple inheritance and composition.")

if __name__ == "__main__":
    main()
