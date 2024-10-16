from compass import Compass

class Bee:
    def __init__(self, row, col, speed, perception):
        self.row = row
        self.col = col
        self._speed = speed
        self._perception = perception
        self._compass = Compass(row, col, speed)
        self.dest_row = None
        self.dest_col = None
        self.pollen = None 

class HoneyBee:
    def __init__(self, row, col, speed, perception):
        self.row = row
        self.col = col
        self._speed = speed
        self._perception = perception
        self._compass = Compass(row, col, speed)
        self.dest_row = None
        self.dest_col = None
        self.pollen = None 
        self.randomsearch = False
        self.randomsearches = 5

class DesertBee:
    def __init__(self, row, col, speed, perception, hive_row, hive_col):
        self.row = row
        self.col = col
        self._speed = speed
        self._perception = perception
        self._compass = Compass(row, col, speed)
        self.dest_row = None
        self.dest_col = None
        self.pollen = None 
        self.path = [(hive_col, hive_row)]
        self.current_path = [(hive_col, hive_row)]
        self.path_position = 0
        self.following_path = False

class Wasp:
    def __init__(self, row, col, speed):
        self.row = row
        self.col = col
        self._speed = speed
        self._compass = Compass(row, col, speed)