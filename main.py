import comand_system

folder_name = "gamesave"
file_name = "seabattle_save.json"
start, data = comand_system.start(folder_name, file_name)

if start:
    comand_system.game(folder_name, file_name, data)
