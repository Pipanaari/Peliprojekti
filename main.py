import os, json, requests, tkinter as tk

SERVER = "http://127.0.0.1:3000"
ageCheck = 1
AwesomeList = []
returnValue = ""
inventory =[]
islandMap = ""
currentRoom = ""
action = ""
hint = ""
itemUsed = ""
def amountLeft() :
    num = (5 - len(inventory))
    text = ''
    if num > 1 :
        text = f"You could see the whole island from up here, you still see {num} pieces of trash left.\n"
    elif num == 1: 
        text = f"You could see the whole island from up here, you still see {num} piece of trash left.\n"
    else : 
        text = "You could see the whole island from up here, it's as clean as ever.\n"
    return text

def clear(): 
    #os.system("cls")
    pass

def gameIntro():
    global returnValue
    try:
        with open("intro.txt", "r") as intro:
            introTxt = intro.read()
            returnValue += introTxt + "\n"
    except FileNotFoundError:
        returnValue += "intro not found" + "\n"
    except IOError:
        returnValue += "Error occured while handling intro text" + "\n"
    
gameOver = 1
def gameIterate(command, restart): 
    global gameOver, returnValue, inventory, islandMap, currentRoom, action, hint, itemUsed
    returnValue = ""
    if restart:
        gameOver = 1

    if gameOver == 1:
        clear()
        gameIntro()
        inventory = []
        islandMap = {
            "west lake": {
                "rooms" : ["cliffs", "vines", "south roads"],
                "usable" : {
                    "plastic bottle" : ["You filled the plastic bottle full of water.\n", 0, 0, 0],
                    "binoculars" : ["Looking east you could see the other side of the lake from here.\nNothing that interesting though.\n", "You looked into the water...\nThese don't make the water any clearer to see through...\n", 4, 4, 0]
                }
            },
            "cliffs" : {
                "item" : ["glass shard", 0], #[item name, id]
                "rooms" : ["west lake", "north roads"],
                "hint" : "It looks like you could almost get on top of these cliffs, but it's just beyond your reach.\n",
                "usable" : {
                    "box" : ["You origamied the cardboard into a sturdy stool. With the stool down, you can now jump up from here!\n", "With the cardboard stool down you're able to jump on top from here!\n", 3, 3, 0] #[All use messages, tag, id, 0 = reusable 1 = one time use]
                },
                "unlockable" : "top cliffs"
            },
            "top cliffs" : {
                "item" : ["plastic bottle", 2],
                "rooms" : ["cliffs"],
                "usable" : {
                    "binoculars" : [amountLeft, 0, 0, 0]
                }
            },
            "vines" : {
                "rooms" : ["west lake", "north roads"],
                "usable" : {
                    "glass shard" : ["You sliced a way open with the sharp piece of glass! You can now go through.\n", 0, 1, 1]
                },
                "unlockable" : "behind vines"
            },
            "behind vines" : {
                "item" : ["box", 1],
                "rooms" : ["vines"]
            },
            "north roads" : {
                "item" : ["metal scrap", 0],
                "rooms" : ["cliffs", "vines"]
            },
            "south roads" : {
                "rooms" : ["west lake", "boulder", "east lake"]
            },
            "boulder" : {
                "item" : ["binoculars", 0],
                "rooms" : ["south roads"],
                "usable" : {
                    "binoculars" : ["Standing on top of the boulder, you could see some more trash on top of the cliffs.\n", "You can see the top of the cliffs look as clean as ever!\n", 2, 0, 0]
                }
            },
            "east lake" : {
                "rooms" : ["south roads"],
                "hint" : "There's something at the distant, but you can't quite make it out.\n",
                "usable" : {
                    "binoculars" : ["There's a cardboard box behind some vines in the distance! Maybe you can figure out a way to get past the vines.\n", "There's a cardboard box behind the recently cut vines. Did you really return here to admire your work from afar?\n","There's not a cardboard box behind some vines in the distance. It also looks like some of the vines got shorter.\n", 1, 0, 0],
                    "plastic bottle" : ["You filled the plastic bottle full of water.\n", 0, 0, 0]
                }
            }
        }
        currentRoom = "west lake"
        action = ''
        hint = ''
        itemUsed = ''
        gameOver = 0
    def loadGame():
        global islandMap, inventory, currentRoom, returnValue

        try:
            response = requests.get(SERVER + "/load")

            if response.status_code == 404:
                returnValue += "Save file not found." + "\n"
                return
            elif response.status_code != 200:
                returnValue += "Failed to load game." + "\n"
                return

            saveObject = response.json()
            saveObject["islandMap"]["top cliffs"]["usable"]["binoculars"][0] = amountLeft

            islandMap = saveObject["islandMap"]
            inventory = saveObject["inventory"]
            currentRoom = saveObject["currentRoom"]

            returnValue += "Game loaded successfully!" + "\n"

        except requests.exceptions.RequestException:
            returnValue += "Could not connect to the server." + "\n"
        except (KeyError, TypeError, IndexError, ValueError):
            returnValue += "Invalid save data." + "\n"
    def saveGame():
        global returnValue
        islandMap["top cliffs"]["usable"]["binoculars"][0] = ''

        saveObject = {
            "islandMap": islandMap,
            "inventory": inventory,
            "currentRoom": currentRoom,
        }

        try:
            response = requests.post(SERVER + "/save", json=saveObject)
            if response.status_code == 200:
                returnValue += "Game saved successfully!" + "\n"
            else:
                returnValue += "Failed to save game." + "\n"
        except requests.exceptions.RequestException:
            returnValue += "Could not connect to the server." + "\n"
        finally:
            islandMap["top cliffs"]["usable"]["binoculars"][0] = amountLeft
    def generalUse(used = 0) :
        if used == 1 :
            if command[1] == "plastic bottle" : 
                inventory.remove("plastic bottle")
                inventory.append("water bottle")
        else :
            if command[1] == "binoculars" :
                returnValue += f"You didn't see anything interesting with the {command[1]}.\nMaybe you could get a cooler view on top of something." + "\n"
            elif command[1] == "water bottle" :
                returnValue += f"You poured the water out from the bottle,\nthus becoming an empty plastic bottle again." + "\n"
                inventory.remove("water bottle")
                inventory.append("plastic bottle")
            else :
                if command[1][::-1][0] == "s" :
                    returnValue += f"The {command[1]} don't seem too useful here." + "\n"
                else :
                    returnValue += f"The {command[1]} doesn't seem too useful here." + "\n"
    def changeMap(id = 0) : #item id is checked with usable item's tag. If they match the usable item's use message gets changed
        for n in islandMap :
            if "usable" in islandMap[n] :
                for x in islandMap[n]["usable"] :
                    itemList = islandMap[n]["usable"][x]
                    if id == itemList[len(itemList) - 3] and id != 0 :
                        if len(itemList) >= 5 :
                            del islandMap[n]["usable"][x][0]
    def error(reason):
        global returnValue
        if reason == "getNoItem":
            returnValue += "There is no such item." + "\n"
        elif reason == "command":
            returnValue += "That move isn't in your arsenal." + "\n"
        elif reason == "wrong-item":
            returnValue += f"You searched for the {command[1]} but you couldn't find such a thing." + "\n"
        elif reason == "parameter":
            returnValue += f"'{command[0]}' requires a parameter divided by a space" + "\n"
        elif reason == "go":
            returnValue += f"You tried to '{command[0]}', but didn't know where." + "\n"
        else:
            returnValue += "Invalid move!" + "\n"
    def status(action = '',hint = '', item_used = '', item_spotted = ''):
        global returnValue
        returnValue += f'''{action}{hint}{item_used}{item_spotted}=====================================================
Currently in: {currentRoom}
====================================================='''
    class Player:
        def __init__(self, name, currentRoom, items):
            self.name = name
            self.currentRoom = currentRoom
            self.items = items
    quit = 0
    if len(inventory) < 5 and quit == 0:
        roomInfo = islandMap[currentRoom]
        itemSpotted = ''
        action = ''
        itemUsed = ''
        command = command.split(" ", 1)
        try :
            if command[0] == "go":                          #All logic in the 'go' command
                    check = 0
                    for n in roomInfo["rooms"]:
                        if command[1] == n:
                            currentRoom = command[1]
                            action = f"You walked to the {currentRoom}.\n"
                            check = 1
                    if check == 0:
                        error("go")
            elif command[0] == "get" and (command[1] or command[1] == ''):  #All logic in the 'get' command
                try :
                    if command[1] == roomInfo["item"][0]:
                        inventory.append(command[1])
                        action = f"You collected the {command[1]}!\n"
                        if roomInfo["item"][1] != 0 :
                            changeMap(roomInfo["item"][1])
                        del islandMap[currentRoom]["item"]
                    else :
                        error()
                except :
                    error("getNoItem")
            elif command[0] == "use" :                      #All logic in the 'use' command
                    if command[1] in inventory:
                        try :
                            if command[1] in roomInfo["usable"] :
                                itemUsed = roomInfo["usable"][command[1]][0]
                                if not isinstance(itemUsed, str) :
                                    itemUsed = itemUsed()
                                if "hint" in roomInfo:
                                    del islandMap[currentRoom]["hint"]
                                if "unlockable" in roomInfo:
                                    islandMap[currentRoom]["rooms"].append(roomInfo["unlockable"])
                                    del islandMap[currentRoom]["unlockable"]
                                itemList = roomInfo["usable"][command[1]]
                                if itemList[len(itemList) - 2] != 0 :   #Changes any tags sharing the item's id
                                    changeMap(itemList[len(itemList) - 2])
                                if itemList[len(itemList) - 1] == 1 :   #Checks if item is reusable
                                    del islandMap[currentRoom]["usable"][command[1]]
                                action = f"You used the {command[1]}!\n"
                                generalUse(1)
                            else :
                                generalUse()
                        except :
                            generalUse()
                    else :
                        error("wrong-item")
            elif command[0] == "save" :
                saveGame()
            elif command[0] == "load" :
                loadGame()
            elif command[0] == "quit" :
                quit = 1
            else:                                           #When player doesn't write any valid command
                error("command")
        except Exception as e:              #Valid command, lacking parameters, since try can only fail after getting through at least one if statement
            print(e)
            error('parameter')
        roomInfo = islandMap[currentRoom]
        if "hint" in roomInfo:
            hint = roomInfo["hint"]
        else :
            hint = ''
        if "item" in roomInfo:
            if roomInfo["item"][0][::-1][0] == 's' :
                itemSpotted = f"You see {roomInfo['item'][0]} littered on the ground.\n"
            else :
                itemSpotted = f"You see a {roomInfo['item'][0]} littered on the ground.\n"
        if len(inventory) >= 5 :
            action += "Congratulaions, you win! You succesfully collected all of the trash!\n" + "\n"
        status(action, hint, itemUsed, itemSpotted) #Prints the status message with each loop with actions and special messages as parameters
        return { "message": returnValue, "currentRoom": currentRoom, "inventory": inventory, "roomInfo": roomInfo["rooms"] }
    gameOver = 1
    return { "message": returnValue, "currentRoom": currentRoom, "inventory": inventory, "roomInfo": roomInfo["rooms"] }
