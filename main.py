import stdio
import math
from compass import Compass
from handin1api import *

def read_map():
    
    try: line = stdio.readLine()
    except EOFError:
        stdio.writeln("ERROR: Invalid configuration line")
        return
    
    config_line = line.split()
    
    if len(config_line) != 4: 
        stdio.writeln("ERROR: Invalid configuration line")
        return

    if not (config_line[0]).isdigit():
        stdio.writeln("ERROR: Invalid configuration line")
        return
    
    board_size = int(config_line[0])

    if not (0 < board_size < 101):
        stdio.writeln("ERROR: Invalid configuration line")
        return
    
    if not (config_line[1]).isdigit():
        stdio.writeln("ERROR: Invalid configuration line")
        return
    
    iterations = int(config_line[1])

    pollen_type = config_line[2] 

    if not (pollen_type in ['s', 'f']):
        stdio.writeln("ERROR: Invalid configuration line")
        return

    pollen_action = config_line[3]

    if not (pollen_action in ['max', 'min', 'sum', 'sort']):
        stdio.writeln("ERROR: Invalid configuration line")
        return
    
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
            return

        object_type = object_info[0]
    
        if not (object_type in ['F', 'B', 'D', 'H', 'W']):
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return 
        
        if not (object_info[1]).isdigit():
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return
    
        x = int(object_info[1])

        if not (-1 < x < board_size - 1):
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return  

        if not (object_info[2]).isdigit():
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return
    
        y = int(object_info[2])

        if not (-1 < y < board_size - 1):
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return  

        if not (object_info[3]).isdigit():
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return
    
        num_info = int(object_info[3])

        if num_info < 0:
            stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
            return  

        if (y, x) in m_arr:
            if object_type == "F":
                stdio.writeln("ERROR: Cannot place flower at already occupied location (" + str(y) + ", " + str(x) +")")
                return
            else:
                stdio.writeln("ERROR: Cannot place hive at already occupied location (" + str(y) + ", " + str(x) +")")
                return

        if object_type == 'F':

            f = Flower(y, x, pollen_type)

            for i in range(num_info): 

                try: line = stdio.readLine()
                except EOFError:
                    stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                    return       

                line_num += 1

                if pollen_type == 's':
                    p = Pollen(line)
                    f.add_pollen(p)
                else:
                    p_info = line.split()

                    if (len(p_info) > 1): 
                        stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                        return

                    try: p = Pollen(float(p_info[0])) 
                    except ValueError:
                        stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                        return
                      
                    f.add_pollen(p)

            m.add_flower(f)
            m_arr.append((y, x))
            
        elif object_type == 'B':

            bh = BeeHive(y, x, num_info)
            
            try: line = stdio.readLine()
            except EOFError:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return

            line_num += 1

            b_info = line.split()

            if len(b_info) != 2:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
            
            if not (b_info[0]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            speed = int(b_info[0]) 

            if not (b_info[1]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            perception = int(b_info[1])
            
            for i in range(num_info):
                b = Bee(y, x, speed, perception)
                bh.add_bee(b)

            m.add_beehive(bh)
            m_arr.append((y, x))

        elif object_type == 'D':

            dbh = DesertBeeHive(y, x, num_info)
            
            try: line = stdio.readLine()
            except EOFError:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return

            line_num += 1

            db_info = line.split()

            if len(db_info) != 2:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
            
            if not (db_info[0]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            speed = int(db_info[0]) 

            if not (db_info[1]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            perception = int(db_info[1])
            
            for i in range(num_info):
                db = DesertBee(y, x, speed, perception)
                dbh.add_bee(db)
            
            m.add_desert_beehive(dbh)
            m_arr.append((y, x))

        elif object_type == 'H':

            hbh = HoneyBeeHive(y, x, num_info)
            
            try: line = stdio.readLine()
            except EOFError:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return

            line_num += 1

            hb_info = line.split()

            if len(hb_info) != 2:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
            
            if not (hb_info[0]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            speed = int(hb_info[0]) 

            if not (hb_info[1]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            perception = int(hb_info[1])
            
            for i in range(num_info):
                hb = HoneyBee(y, x, speed, perception)
                hbh.add_bee(hb)
            
            m.add_honey_beehive(hbh)
            m_arr.append((y, x))

        elif object_type == 'W':
            wh = WaspHive(y, x, num_info)
            
            try: line = stdio.readLine()
            except EOFError:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return

            line_num += 1

            w_info = line.split()

            if len(w_info) != 1:
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
            
            if not (w_info[0]).isdigit():
                stdio.writeln("ERROR: Invalid object setup on line " + str(line_num))
                return
    
            speed = int(w_info[0]) 
            
            for i in range(num_info):
                w = Wasp(y, x, speed)
                wh.add_wasp(w)

            m.add_wasphive(wh)
            m_arr.append((y, x))
            

def test_compass(row, col, speed, map_size, iterations):

    c = Compass(row, col, speed)

    stdio.writeln(str(row) + ", " + str(col))

    for i in range(iterations):
        t = c.get_next_trajectory()
        magnitude = t.get_distance()
        direction = int(t.get_direction_in_degrees())
        
        if direction == 0:
            col += magnitude
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 45:
            component = round(round(math.sqrt((magnitude**2)/2)))
            row += component
            col += component
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 90:
            row += magnitude
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 135:
            component = round(math.sqrt((magnitude**2)/2))
            row += component
            col -= component
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 180:
            col -= magnitude
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 225:
            component = round(math.sqrt((magnitude**2)/2))
            row -= component
            col -= component
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 270:
            row -= magnitude
            stdio.writeln(str(row) + ", " + str(col))
        elif direction == 315:
            component = round(math.sqrt((magnitude**2)/2))
            row -= component
            col += component
            stdio.writeln(str(row) + ", " + str(col))
       
