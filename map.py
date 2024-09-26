class Map:
    def __init__(self, size):
        self.beehives = []
        self.flowers = []
        self._size = size

    def add_beehive(self, beehive):  
        self.beehives.append(beehive)

    def add_flower(self, flower):  
        self.flowers.append(flower)