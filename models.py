class Farmer:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.monthly_harvests = []

    def add_harvest(self, bags):
        self.monthly_harvests.append(bags)

    def get_average_harvest(self):
        total = 0
        for bags in self.monthly_harvests:
            total += bags
        return total / len(self.monthly_harvests)