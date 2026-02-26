import curses
import json

drone = {
        'x':0,
        'y':0,
        'tile':'@'
        }

map = [["air" for row in range(20)] for i in range(20)]

for i in range(4):
    map[3][i+3] = "wall"

def init_game():
    stdscr = curses.initscr()
    curses.noecho()
    curses.cbreak()
    return stdscr

def exit_game():
    curses.echo()
    curses.nocbreak()
    curses.endwin()

def read_json(file_path):
    with open("tiles.json", 'r') as f:
        data = json.load(f)
    return data

def print_map(scr):
    tiles = read_json("tiles.json")
    for i in range(len(map)):
        for j in range(len(map[0])):
            for tileid in range(len(tiles)):
                if map[i][j] == tiles[tileid]["id"]:
                    scr.addstr(i, j, tiles[tileid]["tile"])

def canmove(x, y):
    tiles = read_json("tiles.json")
    for tileid in range(len(tiles)):
        if tiles[tileid]['id'] == map[y][x]:
            for flag in range(len(tiles[tileid]["flags"])):
                if tiles[tileid]['flags'][flag] == "impassible":
                    return 0
    return 1

def handle_inputs(inp):
    if inp == ord('w') and canmove(drone['x'], drone['y'] - 1):
        drone['y'] -= 1
    elif inp == ord('s') and canmove(drone['x'], drone['y'] + 1):
        drone['y'] += 1
    elif inp == ord('a') and canmove(drone['x'] - 1, drone['y']):
        drone['x'] -= 1
    elif inp == ord('d') and canmove(drone['x'] + 1, drone['y']):
        drone['x'] += 1

def main():
    stdscr = init_game()

    ch = '0'
    while ch != ord('q'):
        stdscr.clear()
        print_map(stdscr)
        stdscr.addstr(drone['y'], drone['x'], drone['tile'])
        stdscr.refresh()
        ch = stdscr.getch()
        handle_inputs(ch)
    exit_game()

main()
