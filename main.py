import stdio
import sys
import stdarray
from compass import Compass
from map import Map 
from beehive import BeeHive
from bee import Bee
from flower import Flower

   
# Global variable
iterations = 0
    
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

    for beehive in map.beehives:
        for bee in beehive.bees:
            map_array[bee.row][bee.col] = "b"
        map_array[beehive._row][beehive._col] = "B"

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

        """ Read Map 
        """ 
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

    global iterations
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
    m_arr = []
    
    line_num = 1

    while True: 
        try: line = stdio.readLine()
        except EOFError:
            return
        
        line_num += 1

        object_info = line.split()
    
        if len(object_info) != 4: 
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            exit()

        object_type = object_info[0]
    
        if not (object_type in ['F', 'B']):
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

        if (y, x) in m_arr:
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

            m.add_flower(f)
            m_arr.append((y, x))
            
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

            m.add_beehive(bh)
            m_arr.append((y, x))

        print_map(m)

if __name__ == "__main__": main()

       