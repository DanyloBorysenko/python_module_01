class Plant():
    """Represents a plant"""
    def __init__(self, name: str, height: int, age_days: int):
        """Initialize a plant with name, height, and age in days."""
        self.name = name
        self.height = height
        self.age_days = age_days
        self.growth = 0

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
    p1 = Plant("Rose", 25, 30)
    print("=== Day 1 ===")
    p1.get_info()
    for day in range(1, 7):
        p1.grow()
        p1.age()
    print("=== Day 7 ===")
    p1.get_info()
    print(f"Growth this week: +{p1.growth}cm")
