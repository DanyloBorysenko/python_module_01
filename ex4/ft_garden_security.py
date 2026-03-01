class SecurePlant():
    """Represents a sucured plant"""

    def __init__(self, name: str):
        """Initialize a plant with name"""
        self.name = name
        self.__height: int = 0
        self.__age: int = 0
        print(f"Plant created: {name.capitalize()}")

    def get_height(self) -> int:
        """return plant's height"""
        return self.__height

    def set_height(self, height: int) -> None:
        """Update the plant's height if the value is non-negative."""
        if height < 0:
            self.err_msg("height", height)
            return
        self.__height = height
        print(f"Height updated: {height}cm [OK]")

    def get_age(self) -> int:
        """return plant's age"""
        return self.__age

    def set_age(self, age: int) -> None:
        """Update the plant's age if the value is non-negative."""
        if age < 0:
            self.err_msg("age", age)
            return
        self.__age = age
        print(f"Age updated: {age} days [OK]")

    def err_msg(self, var_name: str, value: int) -> None:
        """print an error message when a negative value is attempted"""
        print(f"Invalid operation attempted: {var_name} {value}"
              f"{'cm' if var_name == 'height' else ' days'} [REJECTED]")
        print(f"Security: Negative {var_name} rejected")


if __name__ == "__main__":
    rose = SecurePlant("Rose")
    rose.set_height(25)
    rose.set_age(30)

    rose.set_height(-5)
    print()
    print(f"Current plant: {rose.name.capitalize()} "
          f"({rose.get_height()}cm, {rose.get_age()} days)")
