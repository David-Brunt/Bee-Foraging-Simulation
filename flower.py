class Flower:
    def __init__(self, row, col):
        self._row = row
        self._col = col
        self.granules = []

    def add_pollen(self, pollen):  
        self.granules.append(pollen)