#!/usr/bin/env python3

def ft_garden_info() -> None:
    """Print info about my garden"""
    plant = "Rose"
    height = 25
    age = 30
    print("=== Welcome to My Garden ===")
    print("Plant:", plant)
    print(f"Height: {height}cm")
    print("Age:", age, "days")
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_info()
