class Plant():
    """Represents a plant"""
    plant_count = 0

    def __init__(self, name: str, height: int, age_days: int):
        """Initialize a plant with name, height, and age in days."""
        self.name = name
        self.height = height
        self.age_days = age_days
        self.growth = 0
        Plant.plant_count += 1

    def grow(self) -> None:
        """increase plant height and growth by 1 cm"""
        self.height += 1
        self.growth += 1

    def age(self) -> None:
        """increase plant age by 1 day"""
        self.age_days += 1

    def get_info(self) -> None:
        """print current plant status"""
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age_days} days old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120)
    ]
    for p in plants:
        print(f"Created: {p.name.capitalize()} "
              f"({p.height}cm, {p.age_days} days)")
    print()
    print(f"Total plants created: {Plant.plant_count}")
