class BeeHive:
    def __init__(self, row, col):
        self._row = row 
        self._col = col
        self.bees = []

    def add_bee(self, bee):  
        self.bees.append(bee)