from OUTILS.display import *
from random import randint, random, sample
from time import *
from OUTILS.progressBar import showBars
from ASCII.ascii_heroes import character
from OUTILS.save import *

def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    display("Press enter to start the game.")

    isNew:bool=True

    choices:list=[]
    slots:list=[]
    for slotNumber in range(1,maxSaves+1):
        if hasSavefile(slotNumber):
            slots.append(slotNumber)
            choices.append(savefileDesc(loadSave(slotNumber)))

    if len(choices) > 0:
        display("Savefiles detected. Do you want to load one or start a new game?") #handle multiple savefiles
        chosen:str="Back"
        while chosen=="Back":
            if getChoices(["Load savefile","Start a new game"],["",""]) == 0:
                slotChoices:list = choices + ["Back"]
                selectedSlot:int = getChoices(slotChoices,len(slotChoices)*[""])
                chosen = slotChoices[selectedSlot]
                if choesen!="Back":
                    savefile:dict = loadSave(slots[selectedSlot])
                    gameState = savefile["gameState"]
                    gameState["page"] = savefile["page"]
                    display("Savefile succesfully loaded.")
                    isNew = False
            else:
                chosen = "Start a new game"
        else: 
            display("Starting new game.")

    if isNew:
        printText("=== CHARACTER CREATION ===\n")
        sleep(20*speed)
        name:str = ""
        while name == "":
            name = getAnswer("Greetings, adventurer. What may your name be?")
            if name == "":
                display("Please enter a name that is not blank.")
        
        gameState: dict = {
            "name": name,
            "class": "",
            "lastHit": 0,
            "lastMissed": False,
            "maxHealth": 1,
            "maxStamina": 0,
            "maxMana": 0,
            "consumables": {"potion":dict(),"scroll":dict(), "enemy drop":dict(), "other":dict()},
            "maxStorage": 3,
            "level": 1,
            "XP": 0,
            "health": 1,
            "stamina": 0,
            "mana": 0,
            "ally": None,
            "hasSpared": False,
            "firstLoop": True,
            "tempStatModifier": {"health":0,"maxHealth":0,"phyStrength":0,"magicStrength":0,"dodge":0},
            "phyStrength": 1,
            "magicStrength": 1, #multiplicator for each spell
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge":0.05,
            "gold": 0,
            "inventory": [],
            "equipped": {"weapon":None, "armor":None,"amulet":None},
            "unlockedAttacks": ["Cute Punch"]
        }
        
        printText("Pick your class : ")
        sleep(20*speed)
        choix: int = getChoices(["Knight", "Wizard", "Archer"],["","",""])
        if choix == 0:
            gameState["phyStrength"] = 7
            gameState["health"] = 20
            gameState["stamina"] = 10
            gameState["mana"]=7
            gameState["maxMana"]=7
            gameState["maxStamina"] = 10
            gameState["class"] = "knight"

        elif choix == 1:
            gameState["magicStrength"] = 10
            gameState["health"] = 12
            gameState["mana"]=10
            gameState["maxMana"]=10
            gameState["stamina"] = 7
            gameState["maxStamina"] = 7
            gameState["class"] = "wizard"


        elif choix == 2:
            gameState["phyStrength"] = 7
            gameState["health"] = 18
            gameState["mana"]=6
            gameState["maxMana"]=6
            gameState["stamina"] = 8
            gameState["maxStamina"] = 8
            gameState["class"] = "archer"

        gameState["maxHealth"] = gameState["health"]
        #gameState["class"] = class[int(choix)-1]

    display(f"Welcome to the dungeon, honorable {gameState['class'].capitalize()}! Here are your stats :") #add ascii and showBars maybe with a full on cool scene when you discover your player
    for name, val in list(gameState.items())[18:]: #prints whatever shit you find in gameState LMAO
        display(f"\t- {name.capitalize()}: {val}")
    character(gameState)
    showBars(gameState,0,False)
    return gameState
