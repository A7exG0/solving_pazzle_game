
class Field:
    def __init__(self, field):
        import copy
        self.field = copy.deepcopy(field)
        self.rest = self.countEmpty()
    
    def countEmpty(self):
        count = 0 
        for i in range(0, len(self.field)):
            for j in range(0, len(self.field[i])):
                if self.field[i][j] == '0':
                    count+= 1
        return count

    def print(self):
        for i in range(0, len(self.field)):
            for j in range(0, len(self.field[i])):
                print(self.field[i][j], end="")
            print()
        print()
            
    def set(self, obj, pos):
        x, y = pos[0], pos[1]
        for i in range(0, len(obj)):
            for j in range(0, len(obj[i])):
                if x+i >= len(self.field) or y+j >= len(self.field[i]): # если выходим за границы поля
                    return 1
                if obj[i][j] == '-':
                    continue
                if self.field[x+i][y+j] == '0':
                    self.field[x+i][y+j] = obj[i][j]
                else:
                    return 1
        return 0
                    
                    
                