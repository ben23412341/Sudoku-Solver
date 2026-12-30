def in_box(grid, x, y): # return list of all nums in 3x3 box
    list_out = []
    if x < 3:
        a = [0, 1, 2]
    elif x < 6:
        a = [3, 4, 5]
    else:
        a = [6, 7, 8]
    if y < 3:
        b = [0, 1, 2]
    elif y < 6:
        b = [3, 4, 5]
    else:
        b = [6, 7, 8]
    for c in range(3):
        for d in range(3):
            list_out.append(grid[a[c]][b[d]])
    return list_out
        


def solve(grid): # solve the grid and return True if possible, False if not
    for col in range(9):
        for row in range(9):
            if grid[row][col] != 0: # if the number selected is not empty box, go to next box
                continue
            else:
                column = [grid[r][col] for r in range(9)]
                for z in range(1, 10): # places possible numbers
                    if z in column or z in grid[row] or z in in_box(grid, row, col): # check row, column, box
                        continue
                    grid[row][col] = z
                    if solve(grid):
                        return True
                    else:
                        grid[row][col] = 0
                return False # puzzle can't be solved
    return True # no empty cells left = solved
                    

