from functions import *
import sqlite3
# MAIN FUNCTION
def main():
    title = f'''{colors['BLUE']}
----------------------------------------------------------------------------
   _____           _                      _____                   _    
  / ____|         (_)                    |  __ \                 | |   
 | (___    _ __    _    ___    ___       | |__) |   __ _    ___  | | __
  \___ \  | '_ \  | |  / __|  / _ \      |  _  /   / _` |  / __| | |/ /
  ____) | | |_) | | | | (__  |  __/      | | \ \  | (_| | | (__  |   < 
 |_____/  | .__/  |_|  \___|  \___|      |_|  \_\  \__,_|  \___| |_|\_|
          | |                                                       
          |_|                                                       
----------------------------------------------------------------------------                                                                                                   
'''                                                                                            
    connection = sqlite3.connect('C://Users//Jonathan Tutor//Desktop//unit_project//SpiceRack//recipes.db')
    cursor = connection.cursor()
    create_database(connection, cursor)
    while True:
        clear()
        print(title)
        print(f'{colors['RESET']}What would you like to do?')
        print(f'{colors['CYAN']}[View] Recipes')
        print(f'{colors['GREEN']}[Add] Recipe')
        print(f'{colors['RED']}[Delete] Recipe')
        print(f'{colors['MAGENTA']}[Export] Recipe')
        print(f'{colors['YELLOW']}[Modify] Recipe')
        print(f'{colors['RESET']}[Quit]')
        print()
        option = input('> ')
        match option.lower():
            case 'view':
                clear()
                view(connection, cursor)
            case 'add':
                clear()
                add(connection, cursor)
            case 'delete':
                clear()
                delete(connection, cursor)
            case 'export':
                clear()
                export(connection, cursor, None)
            case 'modify':
                clear()
                modify(connection, cursor, None)
            case 'quit':
                connection.close()
                quit()
            case _:
                input('Invalid Option. ENTER to return to title.')
        
if __name__ == '__main__':
    main()