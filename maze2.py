import numpy as np
import random

def generate_maze_dimensions():
    col = np.random.randint(7, 12)
    row = np.random.randint(7, 12)
    return row, col

def create_initial_maze(row, col):
    return np.random.choice(['*'], size=(row, col))

def count_1_neighbors(maze, x, y, row, col):
    one_count = 0
    neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    for nx, ny in neighbors:
        if (1 <= nx < row-1 and 1 <= ny < col-1 and 
            maze[nx][ny] == '1'):
            one_count += 1
    return one_count

def count_dot_neighbors(maze, x, y, row, col):
    dot_count = 0
    neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    for nx, ny in neighbors:
        if (1 <= nx < row-1 and 1 <= ny < col-1 and 
            maze[nx][ny] == '.'):
            dot_count += 1
    return dot_count

def count_star_neighbors(maze, x, y, row, col):
    dot_count = 0
    neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    for nx, ny in neighbors:
        if (maze[nx][ny] == '*'):
            dot_count += 1
    return dot_count

def create_entrances(maze, row, col):
    options = ['top', 'bottom', 'left', 'right']
    chosen_sides = np.random.choice(options, size=2, replace=False)
    
    entrance_points = {}
    entrances = []
    
    if 'top' in chosen_sides:
        top_rand_col = np.random.randint(1, col - 1)
        maze[0][top_rand_col] = 'o'
        maze[1][top_rand_col] = '.'
        entrance_points['top'] = top_rand_col
        entrances.append((0, top_rand_col))
        
    if 'bottom' in chosen_sides:
        bottom_rand_col = np.random.randint(1, col - 1)
        maze[row-1][bottom_rand_col] = 'o'
        maze[row-2][bottom_rand_col] = '.'
        entrance_points['bottom'] = bottom_rand_col
        entrances.append((row-1, bottom_rand_col))

    if 'left' in chosen_sides:
        left_rand_row = np.random.randint(1, row - 1)
        maze[left_rand_row][0] = 'o'
        maze[left_rand_row][1] = '.'
        entrance_points['left'] = left_rand_row
        entrances.append((left_rand_row, 0))

    if 'right' in chosen_sides:
        right_rand_row = np.random.randint(1, row - 1)
        maze[right_rand_row][col-1] = 'o'
        maze[right_rand_row][col-2] = '.'
        entrance_points['right'] = right_rand_row
        entrances.append((right_rand_row, col-1))
    
    if len(entrances) >= 2:
        i, j = entrances[1]
        maze[i][j] = 'e'
    
    return maze, entrance_points, entrances

def find_first_dot(maze, row, col):
    for x in range(0, row-1):
        for y in range(0, col-1):
            if maze[x][y] == 'o':
                neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
                for i, j in neighbors:
                    if maze[i][j] == '.':
                        return (i, j)                   
    return None

def condition(maze, row, col):
    for i in range(0, row-1):
        for j in range(0, col-1):
            dots = [maze[i][j], maze[i+1][j], maze[i][j+1], maze[i+1][j+1]]
            
            if dots.count('*') == 4:
                return False
            
            elif dots.count('.') == 4:
                return False
            
            elif (maze[i][j] =='*' and  maze[i+1][j+1]=='*' and  maze[i+1][j]=='.' and maze[i][j+1]=='.') :
                return False
            
            elif (maze[i][j] =='.' and  maze[i+1][j+1]=='.' and  maze[i+1][j]=='*' and maze[i][j+1]=='*') :
                return False
    return True       
            
def dfs(maze, start, row, col):
    def is_valid_move(x, y):
        if count_dot_neighbors(maze, x, y, row, col) >= 2:  
            return False
            
        neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
        for nx, ny in neighbors:
            if (1 <= nx < row-1 and 1 <= ny < col-1 and 
                maze[nx][ny] == '.'):
                if count_dot_neighbors(maze, nx, ny, row, col) >= 3: 
                    return False
        return True
    
    visited = set()
    i, j = start
    visited.add((i, j))
    maze[i][j] = '.'
    
    neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
    random.shuffle(neighbors)
    
    for next_i, next_j in neighbors:
        if (1 <= next_i < row-1 and 
            1 <= next_j < col-1 and 
            (next_i, next_j) not in visited and 
            maze[next_i][next_j] == '*' and
            is_valid_move(next_i, next_j)):
            dfs(maze, (next_i, next_j), row, col)
            
    return maze






def correct_path(maze, start, row, col,stack,visited):
    i, j = start

    if maze[i][j]=='.':
        maze[i][j] = '1'
        visited.add((i, j)) 
        
    stack.append((i, j))
        
    neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
    for next_i, next_j in neighbors: 
            if maze[next_i][next_j]=='e':
                for i, j in stack:
                    maze[i][j] = '@'
                return True
            
            if (1 <= next_i < row-1 and 
                1 <= next_j < col-1 and 
                maze[next_i][next_j] == '.' and
                (next_i, next_j) not in visited):
                    correct_path(maze, (next_i, next_j), row, col,stack,visited)
                    
    stack.pop() 
    return False
      
def adjust_entrances(maze, entrances, row, col):
    for i, j in entrances:
        neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
        for next_i, next_j in neighbors:
            if (1 <= next_i < row-1 and 
                1 <= next_j < col-1 and 
                maze[next_i][next_j] == '.') and count_dot_neighbors(maze, next_i, next_j, row, col) == 0:
                    
                neighborsnext = [(next_i-1, next_j), (next_i+1, next_j), (next_i, next_j-1), (next_i, next_j+1)]   
                random.choice(neighborsnext)
                for n_i, n_j in neighborsnext:
                    if (1 <= n_i < row-1 and 1 <= n_j < col-1 and count_dot_neighbors(maze, n_i, n_j, row, col) == 2):
                        maze[n_i][n_j] = '.'
                    if (1 <= n_i < row-1 and 1 <= n_j < col-1 and count_dot_neighbors(maze, n_i, n_j, row, col) == 3):
                        maze[n_i][n_j] = '*'
    
    return maze

def check_entrance_paths(maze, entrance_points, row, col):

    top_rand_col = entrance_points.get('top')
    bottom_rand_col = entrance_points.get('bottom')
    left_rand_row = entrance_points.get('left')
    right_rand_row = entrance_points.get('right')
    
    if top_rand_col is not None and maze[1][top_rand_col] == '.':
        if count_dot_neighbors(maze, 1, top_rand_col, row, col) == 0:
            return False
    
    elif bottom_rand_col is not None and maze[row-2][bottom_rand_col] == '.':
        if count_dot_neighbors(maze, row-2, bottom_rand_col, row, col) == 0:
            return False
    
    elif left_rand_row is not None and maze[left_rand_row][1] == '.':
        if count_dot_neighbors(maze, left_rand_row, 1, row, col) == 0:
            return False
    
    elif right_rand_row is not None and maze[right_rand_row][col-2] == '.':
        if count_dot_neighbors(maze, right_rand_row, col-2, row, col) == 0:
            return False
    
    return True

def check_circle(maze, start, row, col):
    visited = set()
    stack = [start]
    while stack:
        i, j = stack.pop()
            
        if (i, j) in visited:
            continue
            
        visited.add((i, j))
        maze[i][j] = '1'  
        
        if count_1_neighbors(maze, i, j, row, col) >= 2:
            return True
        
        neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
        for next_i, next_j in neighbors:
            if (1 <= next_i < row-1 and 
                1 <= next_j < col-1 and 
                maze[next_i][next_j] == '.' and
                (next_i, next_j) not in visited):
                stack.append((next_i, next_j))
    return False  


def print_maze(maze, row, col):
    for i in range(0, row):
        for j in range(0, col):
            print(maze[i][j], end=" ")
        print()

def generate_maze():
    
    row, col = generate_maze_dimensions()
    maze = create_initial_maze(row, col)
    
    maze, entrance_points, entrances = create_entrances(maze, row, col)
    
    
    start = find_first_dot(maze, row, col)
    if start is None:
        return generate_maze()       
       
    maze = dfs(maze, start, row, col)
    maze = adjust_entrances(maze, entrances, row, col)
   
    return maze,row,col,start,entrance_points

def generate_maze_fixed_entrances():
    
    row, col = generate_maze_dimensions()
    maze = create_initial_maze(row, col)
    
    maze[0][col-2] = 'o'
    maze[1][col-2] = '.'
    entrances = [(0, col-2)]
    
    maze[row-1][1] = 'e'
    maze[row-2][1] = '.'
    entrances.append((row-1, 1))
    
    entrance_points = {'top': col-2, 'bottom': 1}
    
    start = (1, col-2)  
    
    maze = dfs(maze, start, row, col)
    maze = adjust_entrances(maze, entrances, row, col)
    
    return maze,row,col,start,entrance_points

def main():
    while True:
        print("\n chose   :")
        print("1. o and e are just in one position")
        print("2. o and e be random")
        print("3. exit")
        
        choice = input("  say  : ")
        
        if choice == "1":
            while True:
                maze,row,col,start,entrance_points=generate_maze_fixed_entrances()

                if not check_entrance_paths(maze, entrance_points, row, col):
                    continue
                
                elif not condition(maze,row, col):
                    continue 
                
                elif check_circle(maze, start, row, col):
                    continue
                
                for i in range(1, row-1):
                    for j in range(1, col-1):
                        if maze[i][j] == '1':
                            maze[i][j] = '.' 
                
                stack=[]
                visited=set()
                correct_path(maze, start, row, col,stack,visited)
                
                print_maze(maze, row, col)
                break
             
        elif choice == "2":
            while True:
                maze,row,col,start,entrance_points=generate_maze()
                if not check_entrance_paths(maze, entrance_points, row, col):
                    continue
                
                elif not condition(maze,row, col):
                    continue 
                
                elif check_circle(maze, start, row, col):
                    continue
                
                for i in range(1, row-1):
                    for j in range(1, col-1):
                        if maze[i][j] == '1':
                            maze[i][j] = '.' 
                            
                stack=[]
                visited=set()
                correct_path(maze, start, row, col,stack,visited)
                
                print_maze(maze, row, col)
                print(start)
                break
                
        elif choice == "3":
            print("byeee lol")
            break
            
        else:
            print("error")

main()
