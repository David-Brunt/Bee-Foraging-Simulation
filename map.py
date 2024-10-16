class Map:
    def __init__(self, size):
        self.beehives = []
        self.desertbeehives = []
        self.honeybeehives = []
        self.wasphives = []
        self.flowers = []
        self._size = size

    def add_beehive(self, beehive):  
        self.beehives.append(beehive)
    
    def add_desertbeehive(self, desertbeehive):  
        self.desertbeehives.append(desertbeehive)

    def add_honeybeehive(self, honeybeehive):  
        self.honeybeehives.append(honeybeehive)
    
    def add_wasphive(self, wasphive):  
        self.wasphives.append(wasphive)

    def add_flower(self, flower):  
        self.flowers.append(flower)