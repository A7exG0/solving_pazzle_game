from Field import Field

game_field = [
         ['x','x', 'x', '0', '0', 'x', 'x', 'x'],
         ['x','x', '0', '0', '0', '0', 'x', 'x'],
         ['x','0', '0', '0', '0', '0', '0', 'x'],
         ['0','0', '0', 'x', 'x', '0', '0', '0'],
         ['0','0', '0', 'x', 'x', '0', '0', '0'],
         ['x','0', '0', '0', '0', '0', '0', 'x'],
         ['x','x', '0', '0', '0', '0', 'x', 'x'],
         ['x','x', 'x', '0', '0', 'x', 'x', 'x']]

objects =[
    [
        ['1']
    ],
    [
        ['2','2']
    ],
    [
        ['-','3'],
        ['3','3']
    ],
    [
        ['4','4'],
        ['4','-']
    ],
    [
        ['-','5','5'],
        ['5','5','5']
    ],
    [
        ['6','6','6']
    ],  
    [
        ['7','7','7'],
        ['-','7','-']
    ],
    [
        ['8','-'],
        ['8','8'],
        ['8','-']
    ],
        [
        ['9'],
        ['9'],
        ['9']
    ],
    [
        ['-','a','-'],
        ['a','a','a'],
        ['-','a','-']
    ],
    [
        ['b','-'],
        ['b','b']
    ]
    ]

def play(field_obj, objects):
    if field_obj.countEmpty() == 0:
        field_obj.print()
        return
    # field_obj.print()
    
    field = field_obj.field
    copy_objects = objects[:]
    obj = copy_objects.pop()
    
    for i in range(0, len(field)):
        for j in range(0, len(field[i])):
            new_field_obj = Field(field)
            mistake = new_field_obj.set(obj, pos=(i, j))
            if mistake:
                continue 
            play(new_field_obj, copy_objects)
            

 
field_obj = Field(game_field)

play(field_obj, objects)           

field_obj.print()

