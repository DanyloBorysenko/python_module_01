class Plant():
    """Represents a plant"""
    def __init__(self, name: str, height: int, age: int):
        """Initialize a plant with name, height, and age."""
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def get_info(self) -> str:
        """return str that contains
        name, class name, height, and age of plant"""
        return (f"{self.name} ({self.__class__.__name__}): "
                f"{self.height}cm, {self.age} days")


class Flower(Plant):
    """Represents a flower"""
    def __init__(self, name: str, height: int, age: int, color: str):
        """Initialize a flower with name, height, age, and color."""
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        """represent ability to blow"""
        print(f"{self.name} is blooming beautifully!")

    def get_info(self) -> None:
        """print name, class name, height, age, and color of flower"""
        plant_info = super().get_info()
        print(f"{plant_info}, {self.color} color")
        self.bloom()


class Tree(Plant):
    """Represents a tree"""
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int):
        """Initialize a tree with name, height, age, and trunk diameter."""
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        """represent ability to produce a shade"""
        print(f"{self.name} provides {int(1.56 * self.trunk_diameter)}"
              f" square meters of shade")

    def get_info(self):
        """print name, class name, height, age, and trunk diameter of tree"""
        plant_info = super().get_info()
        print(f"{plant_info}, {self.trunk_diameter}cm diameter")
        self.produce_shade()


class Vegetable(Plant):
    """Represents a vegetable"""
    def __init__(self, name: str, height: int, age: int,  harvest_season: str,
                 nutritional_value: str):
        """Initialize a vegetable with name, height, age, and harvest
        season."""
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_info(self):
        """print name, class name, height, age, harvest season,
        and nutritional value of vegetable"""
        plant_info = super().get_info()
        print(f"{plant_info}, {self.harvest_season} harvest")
        print(f"{self.name} is rich in {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("rose", 10, 20, "red")
    rose.get_info()
    sunflower = Flower("sunflower", 10, 20, "yellow")
    sunflower.get_info()
    print()
    oak = Tree("Oak", 500, 1825, 50)
    oak.get_info()
    maple = Tree("Maple", 300, 730, 40)
    maple.get_info()
    print()
    tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
    tomato.get_info()
    carrot = Vegetable("Carrot", 15, 105, "summer", "beta-carotene")
    carrot.get_info()
