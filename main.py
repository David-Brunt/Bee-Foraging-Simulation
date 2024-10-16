import stdio
import sys
import stdarray
from map import Map 
from hives import BeeHive, DesertBeeHive, HoneyBeeHive, WaspHive
from entities import Bee, HoneyBee, DesertBee, Wasp
from flower import Flower

def print_map(map):
    """
    Prints the given map out to standard output in the format specified in
    the project specification.

    Args:
        map (map object): The game board
    """
    row_max = map._size
    col_max = map._size

    map_array = stdarray.create2D(row_max, col_max, "")

    for wasphive in map.wasphives:
        for wasp in wasphive.wasps:
            map_array[wasp.row][wasp.col] = "w"
        map_array[wasphive._row][wasphive._col] = "W"

    for beehive in map.beehives:
        for bee in beehive.bees:
            map_array[bee.row][bee.col] = "b"
        map_array[beehive._row][beehive._col] = "B"

    for honeybeehive in map.honeybeehives:
        for honeybee in honeybeehive.honeybees:
            if map_array[honeybee.row][honeybee.col] == "b":
                map_array[honeybee.row][honeybee.col] = "m"
            else:
                if honeybee._compass.is_scout():
                    map_array[honeybee.row][honeybee.col] = "s"
                else:
                    map_array[honeybee.row][honeybee.col] = "f"
        map_array[honeybeehive._row][honeybeehive._col] = "H"
    
    for desertbeehive in map.desertbeehives:
        for desertbee in desertbeehive.desertbees:
            if map_array[desertbee.row][desertbee.col] in ["b", "s", "f"]:
                map_array[honeybee.row][honeybee.col] = "m"
            elif map_array[desertbee.row][desertbee.col] != "m":
                map_array[desertbee.row][desertbee.col] = "d"
        map_array[desertbeehive._row][desertbeehive._col] = "D"
                
    for flower in map.flowers:
        map_array[flower._row][flower._col] = "F"

    divider = "   +"
    for i in range(0, col_max):
        divider += "---+"

    stdio.write("    ")
    for i in range(0, col_max):
        stdio.write(f"{i:03}" + " ")
    stdio.writeln()
    stdio.writeln(divider)
    
    for k in range(row_max-1, -1, -1):
        stdio.write(f"{k:03}" + "|")
        for j in range(0, col_max): 
            if map_array[k][j] == "":
                stdio.write("   " + "|")
            else:
                stdio.write(" " + map_array[k][j] + " |")
        stdio.writeln()
        stdio.writeln(divider)

def move_bee(bee, map):
    map_size = map._size
    c = bee._compass
    row = bee.row
    col = bee.col

    t = c.get_next_trajectory()
    magnitude = t.get_distance()
    direction = t.get_direction_in_degrees()
    
    if (bee.dest_row == None): 
        if direction == 0.0:
            col += magnitude
        elif direction == 45.0:
            row += magnitude
            col += magnitude
        elif direction == 90.0:
            row += magnitude
        elif direction == 135.0:
            row += magnitude
            col -= magnitude
        elif direction == 180.0:
            col -= magnitude
        elif direction == 225.0:
            row -= magnitude
            col -= magnitude
        elif direction == 270.0:
            row -= magnitude
        elif direction == 315.0:
            row -= magnitude
            col += magnitude

        if row > map_size-1:
            row = map_size-1
        elif row < 0:
            row = 0

        if col > map_size-1:
            col = map_size-1
        elif col < 0:
            col = 0

        bee.row = row 
        bee.col = col 

    else:
        # Calculate the row and column differences
        dest_row = bee.dest_row
        dest_col = bee.dest_col

        row_diff = dest_row - row
        col_diff = dest_col - col
    
        # Determine the maximum possible diagonal moves we can make
        diag_moves = min(abs(row_diff), abs(col_diff))
    
        
        # Determine the direction of diagonal move (normalized to 1, -1, or 0)
        if row_diff > 0:
            row_step = 1
        elif row_diff < 0:
            row_step = -1
        else:
            row_step = 0

        if col_diff > 0:
            col_step = 1
        elif col_diff < 0:
            col_step = -1
        else:
            col_step = 0

        # Apply diagonal moves first
        if diag_moves >= magnitude:
            # If we can make all moves diagonally
            new_row = row + row_step * magnitude
            new_col = col + col_step * magnitude
        else:
            # Make diagonal moves and then finish with straight moves
            new_row = row + row_step * diag_moves
            new_col = col + col_step * diag_moves
            
            remaining_moves = magnitude - diag_moves
            
            # Determine if we move vertically or horizontally after diagonal moves
            if abs(row_diff) > abs(col_diff):
                # Move vertically if we still have row difference left
                new_row += row_step * remaining_moves
            else:
                # Move horizontally if we still have column difference left
                new_col += col_step * remaining_moves
        
        if new_row > map_size-1:
            new_row = map_size-1
        elif new_row < 0:
            new_row = 0

        if new_col > map_size-1:
            new_col = map_size-1
        elif new_col < 0:
            new_col = 0

        bee.row = new_row
        bee.col = new_col

def move_desertbee(desertbee, desertbeehive, map):
    map_size = map._size
    c = desertbee._compass
    row = desertbee.row
    col = desertbee.col

    t = c.get_next_trajectory()
    magnitude = t.get_distance()
    direction = t.get_direction_in_degrees()
    
    if (desertbee.dest_row == None): 
        if desertbee.following_path == False:
            if direction == 0.0:
                col += magnitude
            elif direction == 45.0:
                row += magnitude
                col += magnitude
            elif direction == 90.0:
                row += magnitude
            elif direction == 135.0:
                row += magnitude
                col -= magnitude
            elif direction == 180.0:
                col -= magnitude
            elif direction == 225.0:
                row -= magnitude
                col -= magnitude
            elif direction == 270.0:
                row -= magnitude
            elif direction == 315.0:
                row -= magnitude
                col += magnitude

            if row > map_size-1:
                row = map_size-1
            elif row < 0:
                row = 0

            if col > map_size-1:
                col = map_size-1
            elif col < 0:
                col = 0
        
            add_bee_path(desertbee.row, desertbee.col, row, col, desertbee.current_path)
            desertbee.row = row 
            desertbee.col = col 
        else:
            if desertbee.path_postion + magnitude < len(desertbee.path):
                row = (desertbee.path[desertbee.path_postion + magnitude])[0]
                col = (desertbee.path[desertbee.path_postion + magnitude])[1]
                add_bee_path(desertbee.row, desertbee.col, row, col, desertbee.current_path)
                desertbee.row = row 
                desertbee.col = col
            else:
                desertbee.dest_row = (desertbee.path[len(desertbee.path)-1])[0]
                desertbee.dest_col = (desertbee.path[len(desertbee.path)-1])[1]
    
    if desertbee.dest_row != None:
        # Calculate the row and column differences
        dest_row = desertbee.dest_row
        dest_col = desertbee.dest_col

        row_diff = dest_row - row
        col_diff = dest_col - col
    
        # Determine the maximum possible diagonal moves we can make
        diag_moves = min(abs(row_diff), abs(col_diff))
    
        
        # Determine the direction of diagonal move (normalized to 1, -1, or 0)
        if row_diff > 0:
            row_step = 1
        elif row_diff < 0:
            row_step = -1
        else:
            row_step = 0

        if col_diff > 0:
            col_step = 1
        elif col_diff < 0:
            col_step = -1
        else:
            col_step = 0

        # Apply diagonal moves first
        if diag_moves >= magnitude:
            # If we can make all moves diagonally
            new_row = row + row_step * magnitude
            new_col = col + col_step * magnitude
        else:
            # Make diagonal moves and then finish with straight moves
            new_row = row + row_step * diag_moves
            new_col = col + col_step * diag_moves
            
            remaining_moves = magnitude - diag_moves
            
            # Determine if we move vertically or horizontally after diagonal moves
            if abs(row_diff) > abs(col_diff):
                # Move vertically if we still have row difference left
                new_row += row_step * remaining_moves
            else:
                # Move horizontally if we still have column difference left
                new_col += col_step * remaining_moves
        
        if new_row > map_size-1:
            new_row = map_size-1
        elif new_row < 0:
            new_row = 0

        if new_col > map_size-1:
            new_col = map_size-1
        elif new_col < 0:
            new_col = 0

        desertbee.row = new_row
        desertbee.col = new_col

# stores all points the bee passes through
def add_bee_path(bee_row, bee_col, finish_row, finish_col, current_path):
    # Determine whether we move positively (1) or negatively (-1) along each axis, or stay (0)
    x_step = 1 if finish_row > bee_row else -1 if finish_row < bee_row else 0
    y_step = 1 if finish_col > bee_col else -1 if finish_col < bee_col else 0
    
    # Continue moving until we reach the destination (p, q)
    while (bee_row, bee_col) != (finish_row, finish_col):
        # Update current position
        if bee_row != finish_row:
            bee_row += x_step
        if bee_col != finish_col:
            bee_col += y_step
        
        # Append the new position to the path
        current_path.append((bee_row, bee_col))
    
    return current_path
    
def move_scout(honeybee, home_hive, map):
    map_size = map._size
    c = honeybee._compass
    row = honeybee.row
    col = honeybee.col

    t = c.get_next_trajectory()
    magnitude = t.get_distance()
    direction = t.get_direction_in_degrees()
    
    if (honeybee.dest_row == None): 
        if direction == 0.0:
            col += magnitude
        elif direction == 45.0:
            row += magnitude
            col += magnitude
        elif direction == 90.0:
            row += magnitude
        elif direction == 135.0:
            row += magnitude
            col -= magnitude
        elif direction == 180.0:
            col -= magnitude
        elif direction == 225.0:
            row -= magnitude
            col -= magnitude
        elif direction == 270.0:
            row -= magnitude
        elif direction == 315.0:
            row -= magnitude
            col += magnitude

        if row > map_size-1:
            row = map_size-1
        elif row < 0:
            row = 0

        if col > map_size-1:
            col = map_size-1
        elif col < 0:
            col = 0

        honeybee.row = row 
        honeybee.col = col 

    else:
        # Calculate the row and column differences
        dest_row = home_hive._row
        dest_col = home_hive._col

        row_diff = dest_row - row
        col_diff = dest_col - col
    
        # Determine the maximum possible diagonal moves we can make
        diag_moves = min(abs(row_diff), abs(col_diff))
    
        
        # Determine the direction of diagonal move (normalized to 1, -1, or 0)
        if row_diff > 0:
            row_step = 1
        elif row_diff < 0:
            row_step = -1
        else:
            row_step = 0

        if col_diff > 0:
            col_step = 1
        elif col_diff < 0:
            col_step = -1
        else:
            col_step = 0

        # Apply diagonal moves first
        if diag_moves >= magnitude:
            # If we can make all moves diagonally
            new_row = row + row_step * magnitude
            new_col = col + col_step * magnitude
        else:
            # Make diagonal moves and then finish with straight moves
            new_row = row + row_step * diag_moves
            new_col = col + col_step * diag_moves
            
            remaining_moves = magnitude - diag_moves
            
            # Determine if we move vertically or horizontally after diagonal moves
            if abs(row_diff) > abs(col_diff):
                # Move vertically if we still have row difference left
                new_row += row_step * remaining_moves
            else:
                # Move horizontally if we still have column difference left
                new_col += col_step * remaining_moves
        
        if new_row > map_size-1:
            new_row = map_size-1
        elif new_row < 0:
            new_row = 0

        if new_col > map_size-1:
            new_col = map_size-1
        elif new_col < 0:
            new_col = 0

        honeybee.row = new_row
        honeybee.col = new_col

def move_forager(honeybee, home_hive, map):
    map_size = map._size
    c = honeybee._compass
    row = honeybee.row
    col = honeybee.col

    t = c.get_next_trajectory()
    magnitude = t.get_distance()
    direction = t.get_direction_in_degrees()
    
    if honeybee.randomsearch == True: 
        if (honeybee.randomsearches > 0):
            if (honeybee.dest_row == None):
                if direction == 0.0:
                    col += magnitude
                elif direction == 45.0:
                    row += magnitude
                    col += magnitude
                elif direction == 90.0:
                    row += magnitude
                elif direction == 135.0:
                    row += magnitude
                    col -= magnitude
                elif direction == 180.0:
                    col -= magnitude
                elif direction == 225.0:
                    row -= magnitude
                    col -= magnitude
                elif direction == 270.0:
                    row -= magnitude
                elif direction == 315.0:
                    row -= magnitude
                    col += magnitude

                if row > map_size-1:
                    row = map_size-1
                elif row < 0:
                    row = 0

                if col > map_size-1:
                    col = map_size-1
                elif col < 0:
                    col = 0

                honeybee.row = row 
                honeybee.col = col 
            honeybee.randomsearches -= 1 
        else: 
            honeybee.randomsearch = False
            honeybee.randomsearches = 5
            honeybee.dest_row = home_hive._row
            honeybee.dest_col = home_hive._row


    if honeybee.dest_row != None:
        # Calculate the row and column differences
        dest_row = honeybee.dest_row
        dest_col = honeybee.dest_col

        row_diff = dest_row - row
        col_diff = dest_col - col
    
        # Determine the maximum possible diagonal moves we can make
        diag_moves = min(abs(row_diff), abs(col_diff))
    
        
        # Determine the direction of diagonal move (normalized to 1, -1, or 0)
        if row_diff > 0:
            row_step = 1
        elif row_diff < 0:
            row_step = -1
        else:
            row_step = 0

        if col_diff > 0:
            col_step = 1
        elif col_diff < 0:
            col_step = -1
        else:
            col_step = 0

        # Apply diagonal moves first
        if diag_moves >= magnitude:
            # If we can make all moves diagonally
            new_row = row + row_step * magnitude
            new_col = col + col_step * magnitude
        else:
            # Make diagonal moves and then finish with straight moves
            new_row = row + row_step * diag_moves
            new_col = col + col_step * diag_moves
            
            remaining_moves = magnitude - diag_moves
            
            # Determine if we move vertically or horizontally after diagonal moves
            if abs(row_diff) > abs(col_diff):
                # Move vertically if we still have row difference left
                new_row += row_step * remaining_moves
            else:
                # Move horizontally if we still have column difference left
                new_col += col_step * remaining_moves
        
        if new_row > map_size-1:
            new_row = map_size-1
        elif new_row < 0:
            new_row = 0

        if new_col > map_size-1:
            new_col = map_size-1
        elif new_col < 0:
            new_col = 0

        honeybee.row = new_row
        honeybee.col = new_col


def move_wasp(wasp, map):
    map_size = map._size
    c = wasp._compass
    row = wasp.row
    col = wasp.col

    t = c.get_next_trajectory()
    magnitude = t.get_distance()
    direction = t.get_direction_in_degrees()
    
    if direction == 0.0:
        col += magnitude
    elif direction == 45.0:
        row += magnitude
        col += magnitude
    elif direction == 90.0:
        row += magnitude
    elif direction == 135.0:
        row += magnitude
        col -= magnitude
    elif direction == 180.0:
        col -= magnitude
    elif direction == 225.0:
        row -= magnitude
        col -= magnitude
    elif direction == 270.0:
        row -= magnitude
    elif direction == 315.0:
        row -= magnitude
        col += magnitude

    if row > map_size-1:
        row = map_size-1
    elif row < 0:
        row = 0

    if col > map_size-1:
        col = map_size-1
    elif col < 0:
        col = 0

    wasp.row = row 
    wasp.col = col 


def determine_perception_range(current_row, current_col, perception, map): 
    map_size = map._size

    # List to store all map positions in perception range
    perception_range = []

    # The range of rows and columns is determined by x (the max number of moves)
    for r in range(current_row - perception, current_row + perception + 1):
        for c in range(current_col - perception, current_col + perception + 1):
            # Check if the position is within the grid bounds and is not the current position
            if (0 <= r < map_size  and 0 <= c < map_size ) and (r != current_row or c != current_col):
                # Add valid positions to the list
                perception_range.append((r, c))

    return perception_range
    
def simulation(map, iterations): 
    for i in range(iterations):

        #bee movement
        for beehive in map.beehives:
                for bee in beehive.bees:
                    if bee.pollen != None:
                        bee.dest_row = beehive._row
                        bee.dest_col = beehive._col
                        move_bee(bee, map)
                    else: 
                        destination_flower = None
                        for p in range(bee._perception, 0, -1):
                            perception_range = determine_perception_range(bee.row, bee.col, p, map)
                            valid_flowers_in_range = []
                            for flower in map.flowers:
                                if ((flower._row, flower._col) in perception_range) and flower.granules:
                                    valid_flowers_in_range.append(flower)
                            if valid_flowers_in_range:
                                # Sort blocks based on bottom-most preference first, then left-most preference
                                sorted_valid_flowers_in_range = sorted(valid_flowers_in_range, key=lambda valid_flower_in_range: (valid_flower_in_range._row, valid_flower_in_range._col))
                                destination_flower = sorted_valid_flowers_in_range[0]
                        if destination_flower != None: 
                            bee.dest_row = destination_flower._row
                            bee.dest_col = destination_flower._col
                            move_bee(bee, map)
                        else:
                            bee.dest_row = None
                            bee.dest_col = None
                            move_bee(bee, map)
        
        # wasp movement
        for wasphive in map.wasphives:
                for wasp in wasphive.wasps:
                    move_wasp(wasp, map)

        # honey bee movement
        for honeybeehive in map.honeybeehives:
            for honeybee in honeybeehive.honeybees:
                if honeybee._compass.is_scout():
                    if honeybee.dest_row != None: # move to hive
                        move_scout(honeybee, honeybeehive, map)
                    else:
                        #checks if scout sees flower in its perception range
                        scouted_flower = None
                        for p in range(honeybee._perception, 0, -1):
                            perception_range = determine_perception_range(honeybee.row, honeybee.col, p, map)
                            valid_flowers_in_range = []
                            for flower in map.flowers:
                                if ((flower._row, flower._col) in perception_range) and flower.granules:
                                    valid_flowers_in_range.append(flower)
                            if valid_flowers_in_range:
                                # sort blocks based on bottom-most preference first, then left-most preference
                                sorted_valid_flowers_in_range = sorted(valid_flowers_in_range, key=lambda valid_flower_in_range: (valid_flower_in_range._row, valid_flower_in_range._col))
                                scouted_flower = sorted_valid_flowers_in_range[0]
                        
                        if scouted_flower != None: # store flower location and move back to hive
                            honeybee.dest_row = scouted_flower._row
                            honeybee.dest_col = scouted_flower._col
                            move_scout(honeybee, honeybeehive, map)
                            honeybee.dest_row = None
                            honeybee.dest_col = None
                        else: #else move randomly
                            move_scout(honeybee, honeybeehive, map)
                else:
                    if honeybee.dest_row != None:
                        honeybee.dest_row = honeybeehive._row
                        honeybee.dest_col = honeybeehive._col
                        move_forager(honeybee, honeybeehive, map)
                    elif honeybee.randomsearch == True:
                        scouted_flower = None
                        for p in range(honeybee._perception, 0, -1):
                            perception_range = determine_perception_range(honeybee.row, honeybee.col, p, map)
                            valid_flowers_in_range = []
                            for flower in map.flowers:
                                if ((flower._row, flower._col) in perception_range) and flower.granules:
                                    valid_flowers_in_range.append(flower)
                            if valid_flowers_in_range:
                                # sort blocks based on bottom-most preference first, then left-most preference
                                sorted_valid_flowers_in_range = sorted(valid_flowers_in_range, key=lambda valid_flower_in_range: (valid_flower_in_range._row, valid_flower_in_range._col))
                                scouted_flower = sorted_valid_flowers_in_range[0]
                        
                        if scouted_flower != None: # store flower location and move back to hive
                            honeybee.dest_row = scouted_flower._row
                            honeybee.dest_col = scouted_flower._col
                            move_scout(honeybee, honeybeehive, map)
                            honeybee.dest_row = None
                            honeybee.dest_col = None
                        else: #else move randomly
                            move_scout(bee, honeybeehive, map)

        # desert bee movement
        for desertbeehive in map.desertbeehives:
            for desertbee in desertbeehive.desertbees:
                if (desertbee.following_path) or (desertbee.dest_row != None):
                    move_desertbee(desertbee, desertbeehive, map)
                else: 
                    destination_flower = None
                    for p in range(desertbee._perception, 0, -1):
                        perception_range = determine_perception_range(desertbee.row, desertbee.col, p, map)
                        valid_flowers_in_range = []
                        for flower in map.flowers:
                            if ((flower._row, flower._col) in perception_range) and flower.granules:
                                valid_flowers_in_range.append(flower)
                        if valid_flowers_in_range:
                            # Sort blocks based on bottom-most preference first, then left-most preference
                            sorted_valid_flowers_in_range = sorted(valid_flowers_in_range, key=lambda valid_flower_in_range: (valid_flower_in_range._row, valid_flower_in_range._col))
                            destination_flower = sorted_valid_flowers_in_range[0]
                    if destination_flower != None: 
                        desertbee.dest_row = destination_flower._row
                        desertbee.dest_col = destination_flower._col
                        move_desertbee(desertbee, desertbeehive, map)
                    else:
                        desertbee.dest_row = None
                        desertbee.dest_col = None
                        move_desertbee(desertbee, desertbeehive, map)

        #actions

        # checks if bee has landed on wasp or wasp hive and removes bee from game
        for wasphive in map.wasphives:
            for wasp in wasphive.wasps:
                for beehive in map.beehives:
                    if not ((wasp.row == beehive._row) and (wasp.col == beehive._col)): # checks that wasp is not on a bee hive
                        for bee in beehive.bees[:]: # loop through a copy to prevent skipping objects in the list after removing objects
                            if ((bee.row == wasp.row) and (bee.col == wasp.col)) or ((bee.row == wasphive._row) and (bee.col == wasphive._col)):
                                beehive.bees.remove(bee)

        # checks if honey bee has landed on wasp or wasp hive and removes honeybee from game
        for wasphive in map.wasphives:
            for wasp in wasphive.wasps:
                for honeybeehive in map.honeybeehives:
                    if not ((wasp.row == honeybeehive._row) and (wasp.col == honeybeehive._col)): # checks that wasp is not on a honey bee hive
                        for honeybee in honeybeehive.honeybees[:]: # loop through a copy to prevent skipping objects in the list after removing objects
                            if ((honeybee.row == wasp.row) and (honeybee.col == wasp.col)) or ((honeybee.row == wasphive._row) and (honeybee.col == wasphive._col)):
                                honeybeehive.honeybees.remove(honeybee)
        
        # checks if desert bee has landed on wasp or wasp hive and removes bee from game
        for wasphive in map.wasphives:
            for wasp in wasphive.wasps:
                for desertbeehive in map.desertbeehives:
                    if not ((wasp.row == desertbeehive.row) and (wasp.col == desertbeehive.col)): # checks that wasp is not on a desert bee hive
                        for desertbee in desertbeehive.desertbees[:]: # loop through a copy to prevent skipping objects in the list after removing objects
                            if ((desertbee.row == wasp.row) and (desertbee.col == wasp.col)) or ((desertbee.row == wasphive._row) and (desertbee.col == wasphive._col)):
                                desertbeehive.desertbees.remove(desertbee)
                                
        # stores coordinates of all bees
        bee_locations = []
        for beehive in map.beehives:
                for bee in beehive.bees:
                    bee_locations.append((bee.row, bee.col))
        
        # stores coordinates of all honey bees
        honeybee_locations = []
        for honeybeehive in map.honeybeehives:
                for honeybee in honeybeehive.honeybees:
                    honeybee_locations.append((honeybee.row, honeybee.col))
        
        # stores coordinates of all desert bees
        desertbee_locations = []
        for desertbeehive in map.desertbeehives:
                for desertbee in desertbeehive.desertbees:
                    desertbee_locations.append((desertbee.row, desertbee.col))
        
        # stores all loctions in one list
        all_bee_locations = bee_locations + honeybee_locations + desertbee_locations

        # dictionary to store count of all bees at each location that any bee occupy
        all_location_count_dict = {}

        # counts the amount of bees at each location
        for location in all_bee_locations:
            if location in all_location_count_dict:
                all_location_count_dict[location] += 1 # increment the count
            else:
                all_location_count_dict[location] = 1 # start new counter

        # seperate locations with one bee from locations with mulitple bees
        repeated_locations = {key: value for key, value in all_location_count_dict.items() if value > 1}
        non_repeated_locations = [key for key, value in all_location_count_dict.items() if value == 1]

        # pollen collection actions
        for flower in map.flowers:
            # checks if flower has mulitple bees on it
            for location, count in repeated_locations.items(): 
                if (flower._row == location[0]) and (flower._col == location[1]):
                    # as bees that already have pollen or are scouts do not fight for pollen we must remove them from consideration
                    for beehive in map.beehives:
                        for bee in beehive.bees:
                            if (bee.row == location[0]) and (bee.col == location[1]) and (bee.pollen != None):
                                count -= 1 
                    for honeybeehive in map.honeybeehives:
                        for honeybee in honeybeehive.honeybees:
                            if (honeybee.row == location[0]) and (honeybee.col == location[1]) and ((honeybee._compass.is_scout()) or (honeybee.pollen != None)):
                                count -= 1 
                    for desertbeehive in map.desertbeehives:
                        for desertbee in desertbeehive.desertbees:
                            if (desertbee.row == location[0]) and (desertbee.col == location[1]) and (honeybee.pollen != None):
                                count -= 1 

                    # checks if bees are able to collect pollen
                    if (len(flower.granules) >= count):
                        for beehive in map.beehives:
                            for bee in beehive.bees:
                                if (bee.row == location[0]) and (bee.col == location[1]) and (bee.pollen == None):
                                    bee.pollen = flower.granules.pop() # distributes pollen

                        for honeybeehive in map.honeybeehives:
                            for honeybee in honeybeehive.honeybees:
                                if (honeybee.row == location[0]) and (honeybee.col == location[1]) and (honeybee.pollen == None):
                                    #checks if honey bee on flower is a scout or forager and assigns pollen or stores the flower location accordingly
                                    if not honeybee._compass.is_scout():
                                        honeybee.pollen = flower.granules.pop() # distributes pollen
                                        honeybee.dest_row = honeybeehive._row
                                        honeybee.dest_col = honeybeehive._col
                                    else: 
                                        # stores location
                                        honeybee.dest_row = location[0]
                                        honeybee.dest_col = location[1]

                        for desertbeehive in map.desertbeehives:
                            for desertbee in desertbeehive.bees:
                                if (desertbee.row == location[0]) and (desertbee.col == location[1]) and (desertbee.pollen == None):
                                    desertbee.pollen = flower.granules.pop() # distributes pollen
                                    desertbee.dest_row = desertbeehive._row
                                    desertbee.dest_col = desertbeehive._col
                                    desertbee.path = desertbee.current_path 
                    
                    # if bees fight, scouts still store location and scouts continue searching
                    else: 
                        for honeybeehive in map.honeybeehives:
                            for honeybee in honeybeehive.honeybees:
                                if (honeybee.row == location[0]) and (honeybee.col == location[1]) and (honeybee.pollen == None):
                                    # checks if honey bee on flower is a scout or forager and stores the flower location or starts random search (if it has not already begun) respectively
                                    if honeybee._compass.is_scout():
                                        honeybee.dest_row = location[0]
                                        honeybee.dest_col = location[1] 
                                    else:
                                        # starts random search (if it has not already begun)
                                        honeybee.dest_row = None
                                        honeybee.dest_col = None
                                        honeybee.randomsearch = True

            # checks if flower has a single bee on it
            for location in non_repeated_locations:
                # checks if flower has at least one granule and and if so distributes pollen to the bees
                if (flower._row == location[0]) and (flower._col == location[1]): 
                    for beehive in map.beehives:
                        for bee in beehive.bees:
                            if (bee.row == location[0]) and (bee.col == location[1]) and (bee.pollen == None) and (flower.granules):
                                bee.pollen =  flower.granules.pop()

                    for honeybeehive in map.honeybeehives:
                        for honeybee in honeybeehive.honeybees:
                            if (honeybee.row == location[0]) and (honeybee.col == location[1]) and (honeybee.pollen == None):
                                #checks if honey bee on flower is a scout or forager and assigns pollen or stores the flower location accordingly
                                if (not honeybee._compass.is_scout()):
                                    if flower.granules:
                                        honeybee.pollen = flower.granules.pop() # distributes pollen
                                        honeybee.dest_row = honeybeehive._row
                                        honeybee.dest_col = honeybeehive._col
                                    else:
                                        # starts random search (if it has not already begun)
                                        honeybee.dest_row = None
                                        honeybee.dest_col = None
                                        honeybee.randomsearch = True  
                                elif (honeybee._compass.is_scout()) and (flower.granules):
                                    honeybee.dest_row = location[0]
                                    honeybee.dest_col = location[1]

                    for desertbeehive in map.desertbeehives:
                        for desertbee in desertbeehive.desertbees:
                            if (desertbee.row == location[0]) and (desertbee.col == location[1]) and (desertbee.pollen == None) and (flower.granules):
                                desertbee.pollen = flower.granules.pop()
                                desertbee.dest_row = desertbeehive._row
                                desertbee.dest_col = desertbeehive._col
                                desertbee.path = desertbee.current_path
        
        # checks if a bee with pollen has landed on its home hive
        for beehive in map.beehives:
                for bee in beehive.bees: 
                    if (bee.row == beehive._row) and (bee.col == beehive._col) and (bee.pollen != None):
                        beehive.pollen.append(bee.pollen)
                        bee.pollen = None 

        # checks if a forager bee with pollen has landed on its hive
        for honeybeehive in map.honeybeehives:
                for honeybee in honeybeehive.honeybees:
                    if (honeybee.row == honeybeehive._row) and (honeybee.col == honeybeehive._col) and (honeybee.pollen != None):
                        honeybeehive.pollen.append(honeybee.pollen)
                        honeybee.pollen = None
                        honeybee.dest_row = None
                        honeybee.dest_col = None

        # checks if a scout bee has landed on its home hive with location to a flower with pollen           
        for honeybeehive in map.honeybeehives:
            for honeybee in honeybeehive.honeybees:
                scout_locations = []  # stores coordinates of all scount honey bees in hive
                if honeybee._compass.is_scout():
                    scout_locations.append((honeybee.row, honeybee.col))

                scout_location_count_dict = {} # dictionary to store count of scount bees in hive at each location

                # counts amount of scouts in hive at each location
                for location in scout_locations:
                    if location in scout_location_count_dict:
                        scout_location_count_dict[location] += 1 # increment the count
                else:
                    scout_location_count_dict[location] = 1 # start new counter

                scout_repeated_locations = [key for key, value in scout_location_count_dict.items() if value > 1] # list of locations with muliple scount bees in hive
                scout_non_repeated_locations = [key for key, value in scout_location_count_dict.items() if value == 1] # list of locations with just one scount bees in hive

            # determines closest flower scouted by by scout bees landing on hive, relays the location and resets the scout
            for location in scout_repeated_locations: 
                if (honeybeehive._row == location[0]) and (honeybeehive._col == location[1]):
                    scouted_flowers = [] # list of all flowers locations scouted by scouts bees landing on honey bee hive
                    
                    for honeybee in honeybeehive.honeybees:
                        if (honeybee.row == location[0]) and (honeybee.col == location[1]) and (honeybee._compass.is_scout()) and (honeybee.dest_row != None):
                            scouted_flowers.append((honeybee.dest_row, honeybee.dest_col))
            
                for p in range(map.size, 0, -1):
                    perception_range = determine_perception_range(beehive._row, beehive._col, p, map) # checks for scouted flowers in range(mapsize to 1) to find closest 

                    valid_scouted_flowers = []
                    for scouted_flower in scouted_flowers:
                        if scouted_flower in perception_range:
                            valid_scouted_flowers.append((scouted_flower[0], scouted_flower[1]))

                    if valid_scouted_flowers:
                        # Sort blocks based on bottom-most preference first, then left-most preference
                        sorted_scouted_flowers = sorted(valid_scouted_flowers, key=lambda valid_scouted_flower: (valid_scouted_flower[0], valid_scouted_flower[1])) # sorts scouted closest scouted flowers accoriding to bottom-most and left-most flower
                        closest_scouted_flower = sorted_scouted_flowers[0] 
                
                for honeybee in honeybeehive:
                    if (honeybee.row == honeybeehive._row) and (honeybee.row == honeybeehive._col):
                        if (honeybee._compass.is_scout()):
                            honeybee.dest_row = None 
                            honeybee.dest_col = None
                        if (not honeybee._compass.is_scout()) and (honeybee.dest_row == None) and (honeybee.randomsearch == False):
                            honeybee.dest_row = closest_scouted_flower[0]
                            honeybee.dest_row = closest_scouted_flower[1]

            # relays the location of the scouted flower and resets the scout
            for location in scout_non_repeated_locations: 
                if (honeybeehive._row == location[0]) and (honeybeehive._col == location[1]):
                    for honeybee in honeybeehive.honeybees:
                            if (honeybee.row == honeybeehive._row) and (honeybee.row == honeybeehive._col):
                                if (honeybee._compass.is_scout()):
                                    honeybee.dest_row = None 
                                    honeybee.dest_col = None
                                if (not honeybee._compass.is_scout()) and (honeybee.dest_row == None) and (honeybee.randomsearch == False):
                                    honeybee.dest_row = closest_scouted_flower[0]
                                    honeybee.dest_row = closest_scouted_flower[1]

        # checks if a desert bee with pollen has landed on its home hive
        for desertbeehive in map.desertbeehives:
            for desertbee in desertbeehive.desertbees: 
                if (desertbee.row == desertbeehive._row) and (desertbee.col == desertbeehive._col):
                    if desertbee.pollen != None:
                        desertbeehive.pollen.append(desertbee.pollen)
                        desertbee.pollen = None 
                        desertbee.following_path = True
                        desertbee.dest_row = None
                        desertbee.dest_col = None
                        desertbee.path_position = 0
                    if (desertbee.following_path) and (desertbee.pollen == None):
                        desertbee.path = [(desertbeehive._row, desertbeehive._col)]
                        desertbee.following_path = False
                        desertbee.dest_row = None
                        desertbee.dest_col = None
                        desertbee.path_position = 0

        print_map(map)
    
def main():
    if len(sys.argv) < 2: 
        stdio.writeln("ERROR: Too few arguments")
        exit()
    elif len(sys.argv) > 2:
        stdio.writeln("ERROR: Too many arguments")
        exit()

    gui_indicator  = sys.argv[1] 

    if gui_indicator  not in ("0", "1"):
        stdio.writeln("ERROR: Invalid argument: " + gui_indicator)
        exit()
    else: 
        #read map
        try: line = stdio.readLine()
        except EOFError:
            stdio.writeln("ERROR: Invalid configuration line")
            exit()
        
        config_line = line.split()
        
        if len(config_line) != 4: 
            stdio.writeln("ERROR: Invalid configuration line")
            exit()

        if not (config_line[0]).isdigit():
            stdio.writeln("ERROR: Invalid configuration line")
            exit()
        
        board_size = int(config_line[0])

        if not (0 < board_size < 101):
            stdio.writeln("ERROR: Invalid configuration line")
            exit()
        
        if not (config_line[1]).isdigit():
            stdio.writeln("ERROR: Invalid configuration line")
            exit()

        iterations = int(config_line[1])
        
        if iterations < 0:
            stdio.writeln("ERROR: Invalid configuration line")
            exit()

        pollen_type = config_line[2] 

        if not (pollen_type in ['s', 'f']):
            stdio.writeln("ERROR: Invalid configuration line")
            exit()

        pollen_action = config_line[3]

        if not (pollen_action in ['max', 'min', 'sum', 'sort']):
            stdio.writeln("ERROR: Invalid configuration line")
            exit()

        if (pollen_action) == 's' and (pollen_action != 'sort'):
            stdio.writeln("ERROR: Invalid configuration line")
            exit()
        
        m = Map(board_size)
        hive_cords = [] #to store all coordinates of hives while reading board in order to ensure no hives are place on the same coordinates 
        
        line_num = 1

        while True: 
            try: line = stdio.readLine()
            except EOFError:
                break
            
            line_num += 1

            object_info = line.split()
        
            if len(object_info) != 4: 
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()

            object_type = object_info[0]
        
            if not (object_type in ['F', 'B', 'D', 'H', 'W']):
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit() 
            
            if not (object_info[1]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()
        
            x = int(object_info[1])

            if not (-1 < x < board_size):
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()  

            if not (object_info[2]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()
        
            y = int(object_info[2])

            if not (-1 < y < board_size):
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()  

            if not (object_info[3]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()
        
            num_info = int(object_info[3])

            if num_info < 0:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                exit()  

            if (y, x) in hive_cords:
                if object_type == "F":
                    stdio.writeln("ERROR: Cannot place flower at already occupied location (" + str(y) + ", " + str(x) +")")
                    exit()
                else:
                    stdio.writeln("ERROR: Cannot place hive at already occupied location (" + str(y) + ", " + str(x) +")")
                    exit()

            if object_type == 'F':

                f = Flower(y, x)

                for i in range(num_info): 

                    try: line = stdio.readLine()
                    except EOFError:
                        stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                        exit()       

                    line_num += 1

                    if pollen_type == 's':
                        f.add_pollen(line)
                    else:
                        p_info = line.split()

                        if (len(p_info) != 1): 
                            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                            exit()

                        try: p = float(p_info[0]) 
                        except ValueError:
                            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                            exit()
                        
                        f.add_pollen(p)

                m.add_flower(f) # adds newly created hive to map object
                hive_cords.append((y, x)) # adds the newly created hive's coordinates to the hive coordinate list
                
            elif object_type == 'B':

                bh = BeeHive(y, x)
                
                try: line = stdio.readLine()
                except EOFError:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()

                line_num += 1

                b_info = line.split()

                if len(b_info) != 2:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
                
                if not (b_info[0]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                speed = int(b_info[0]) 

                if not (b_info[1]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                perception = int(b_info[1])
                
                for i in range(num_info):
                    b = Bee(y, x, speed, perception)
                    bh.add_bee(b)

                m.add_beehive(bh) # adds newly created hive to map object
                hive_cords.append((y, x)) # adds the newly created hive's coordinates to the hive coordinate list

            elif object_type == 'D':

                dh = DesertBeeHive(y, x)
                
                try: line = stdio.readLine()
                except EOFError:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()

                line_num += 1

                db_info = line.split()

                if len(db_info) != 2:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
                
                if not (db_info[0]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                speed = int(db_info[0]) 

                if not (db_info[1]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                perception = int(db_info[1])
                
                for i in range(num_info):
                    db = DesertBee(y, x, speed, perception, dh._row, dh._col)
                    dh.add_desertbee(db)

                m.add_desertbeehive(dh) # adds newly created hive to map object
                hive_cords.append((y, x)) # adds the newly created hive's coordinates to the hive coordinate list
            
            elif object_type == 'H':

                hh = HoneyBeeHive(y, x)
                
                try: line = stdio.readLine()
                except EOFError:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()

                line_num += 1

                hb_info = line.split()

                if len(hb_info) != 2:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
                
                if not (hb_info[0]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                speed = int(hb_info[0]) 

                if not (hb_info[1]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                perception = int(hb_info[1])
                
                for i in range(num_info):
                    hb = HoneyBee(y, x, speed, perception)
                    hh.add_honeybee(hb)

                m.add_honeybeehive(hh) # adds newly created hive to map object
                hive_cords.append((y, x)) # adds the newly created hive's coordinates to the hive coordinate list
            
            elif object_type == 'W':

                wh = WaspHive(y, x)
                
                try: line = stdio.readLine()
                except EOFError:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()

                line_num += 1

                w_info = line.split()

                if len(w_info) != 1:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
                
                if not (w_info[0]).isdigit():
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    exit()
        
                speed = int(w_info[0]) 
                
                for i in range(num_info):
                    w = Wasp(y, x, speed)
                    wh.add_wasp(w)

                m.add_wasphive(wh) # adds newly created hive to map object
                hive_cords.append((y, x)) # adds the newly created hive's coordinates to the hive coordinate list

        print_map(m)
        
        simulation(m, iterations)

        stdio.writeln("Answer:")

        all_pollen_collected = []
        # collect all pollen from all hives
        for beehive in m.beehives:
            all_pollen_collected.extend(beehive.pollen)
        for honeybeehive in m.honeybeehives:
            all_pollen_collected.extend(honeybeehive.pollen)
        for desertbeehive in m.desertbeehives:
            all_pollen_collected.extend(desertbeehive.pollen)
        # calculates result of game+
        if all_pollen_collected:
            if pollen_action == "max":
                result = max(all_pollen_collected)
                stdio.write(result)
            elif pollen_action == "min":
                result = min(all_pollen_collected)
                stdio.write(result)
            if pollen_action == "sum":
                result = sum(all_pollen_collected)
                stdio.write(result)
            elif pollen_action == "sort":
                all_pollen_collected.sort()
                # Print each pollen with a newline underneith except the last one
                for i, pollen in enumerate(all_pollen_collected):
                    if i < len(all_pollen_collected) - 1:
                        stdio.writeln(pollen)
                    else:
                        stdio.write(pollen)  
        else:
            stdio.write("No pollen collected")
        

if __name__ == "__main__": main()

       