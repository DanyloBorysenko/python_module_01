class Plant():
    """Represents a plant"""
    def __init__(self, name: str, height: int, age_days: int):
        self.name = name.title()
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

    def get_info(self) -> str:
        """return current plant status"""
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """Represents a flowering plant"""
    def __init__(self, name: str, height: int, age_days: int, color: str):
        super().__init__(name, height, age_days)
        self.color = color

    def get_info(self) -> str:
        """return current flowering plant status"""
        return (f"{super().get_info()}, {self.color} flowers (blooming)")


class PrizeFlower(FloweringPlant):
    """Represents a prize plant"""
    def __init__(self, name: str, height: int, age_days: int, color: str,
                 points: int):
        super().__init__(name, height, age_days, color)
        self.points = points

    def get_info(self) -> str:
        """return current prize plant status"""
        return (f"{super().get_info()}, Prize points: {self.points}")


class GardenManager():
    gardens: list["GardenManager"] = []

    @classmethod
    def create_garden_network(cls, owner: str,
                              plants: list[Plant] = None) -> "GardenManager":
        """create a garden network with defined owner"""
        owner = owner.capitalize()
        if plants is None:
            plants = []
        garden = cls(owner, plants)
        cls.gardens.append(garden)
        return garden

    def __init__(self, owner: str, plants: list[Plant]):
        """initialise an owner's garden"""
        self.owner = owner
        self.plants = plants

    def add_plant(self, plant: Plant) -> None:
        """add a new plant to list of plants"""
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def help_grow(self) -> None:
        """call internal plant's method grow() and age()"""
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            plant.age()
            print(f"{plant.name} grew {plant.growth}cm")

    def print_report(self) -> None:
        """print info about all plants in a garden"""
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant.get_info()}")
        print()
        print(f"Plants added: {len(self.plants)}"
              f", Total growth: "
              f"{self.GardenStats.count_total_growth(self.plants)}cm")
        types_count: dict = self.GardenStats.count_plant_types(self.plants)
        print(f"Plant types: "
              f"{types_count['regular']} regular"
              f", {types_count['flowering']} flowering"
              f", {types_count['prize']} prize flowers")

    class GardenStats():
        """class serves to calculate statistics and analitic data"""
        @staticmethod
        def count_plant_types(plants: list[Plant]) -> dict:
            """count regular, flowering, and prize types of plants
            in a garden"""
            types_count = {
                "regular": 0,
                "flowering": 0,
                "prize": 0
            }
            for plant in plants:
                if isinstance(plant, PrizeFlower):
                    types_count["prize"] += 1
                elif isinstance(plant, FloweringPlant):
                    types_count["flowering"] += 1
                elif isinstance(plant, Plant):
                    types_count["regular"] += 1
            return types_count

        @staticmethod
        def count_total_growth(plants: list[Plant]) -> int:
            """calculate total growth of all plants in a garden"""
            total_growth = 0
            for plant in plants:
                total_growth += plant.growth
            return total_growth

        @staticmethod
        def run_height_validation_test(gardens: list["GardenManager"]) -> None:
            """print False if one of plants contains negative height.
            Otherwise True"""
            for garden in gardens:
                for plant in garden.plants:
                    if plant.height < 0:
                        print("Height validation test: False")
                        return
            print("Height validation test: True")

        @staticmethod
        def print_scores(gardens: list["GardenManager"]) -> None:
            """calculate and print info about each garden's score"""
            result = ""
            counter = 1
            for garden in gardens:
                score = 0
                for plant in garden.plants:
                    score += plant.age_days + plant.height + plant.growth
                    if isinstance(plant, PrizeFlower):
                        score += plant.points
                if counter == 1:
                    result += (f"{garden.owner}: {score}")
                else:
                    result += (f", {garden.owner}: {score}")
                counter += 1
            print(f"Garden scores - {result}")

        @staticmethod
        def print_total_gardens(gardens: list["GardenManager"]) -> None:
            """print total gardens managed count"""
            print(f"Total gardens managed: {len(gardens)}")


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()
    alice_garden = GardenManager.create_garden_network("alice")
    jasmine = FloweringPlant("Jasmine", 2, 90, "white")
    bob_garden = GardenManager.create_garden_network("bob", [jasmine])

    rose = FloweringPlant("Rose", 25, 20, "red")
    oak = Plant("Oak Tree", 100, 1800)
    sunflower = PrizeFlower("Sunflower", 50, 90, "yellow", 10)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)
    print()
    alice_garden.help_grow()
    print()
    alice_garden.print_report()
    print()
    GardenManager.GardenStats.run_height_validation_test(GardenManager.gardens)
    GardenManager.GardenStats.print_scores(GardenManager.gardens)
    GardenManager.GardenStats.print_total_gardens(GardenManager.gardens)
