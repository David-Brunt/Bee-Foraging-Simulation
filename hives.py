class BeeHive:
    def __init__(self, row, col):
        self._row = row 
        self._col = col
        self.bees = []
        self.pollen = []

    def add_bee(self, bee):  
        self.bees.append(bee)

class HoneyBeeHive: 
    def __init__(self, row, col):
        self._row = row 
        self._col = col
        self.honeybees = []
        self.pollen = []

    def add_honeybee(self, honeybee):  
        self.honeybees.append(honeybee)

class DesertBeeHive: 
    def __init__(self, row, col):
        self._row = row 
        self._col = col
        self.desertbees = []
        self.pollen = []

    def add_desertbee(self, desertbee):  
        self.desertbees.append(desertbee)

class WaspHive:
    def __init__(self, row, col):
        self._row = row 
        self._col = col
        self.wasps = []

    def add_wasp(self, wasp):  
        self.wasps.append(wasp)
