from random import random, randint, choice
from OUTILS.item import *
from OUTILS.attack import attacks
from OUTILS.display import *
from OUTILS.shop import changeAmountConsumables
from OUTILS.levels import *
from OUTILS.progressBar import *
from ASCII.ascii_heroes import *
from OUTILS.save import saveGame, hasSavefile, maxSaves

"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""

def single_damage(strength:int, defense:int, spell_atk:int)->int:
    """Calculates the damage dealt.

    Args:
        strength (int): The strengh of the player or enemy attacking.
        May be phyStrengh ou magicStrengh depending on the attack kind.
        defense (int): The defense of the one attacked.
        spell_atk (int): The damage specific to the attack.

    Returns:
        int: The damage inflicted.
    """    
    dmg = spell_atk * strength * (10/(100+defense))
    res = round(dmg+0.2*dmg*random()-0.1)
    if spell_atk > 0 and res < 1: #fallback to 1 dmg if non-null atk
        res = 1
    return res



def hasIgnored(attack:dict, ignored:str)->bool:
    """just a silly function checking if an attack bypasses a certain stat (ie: dodge)

    Args:
        attack (dict): the attack we target
        ignored (str): the stat we are checking

    Returns:
        bool: _description_
    """
    return ignored in attack.get("ignore", [])



def chooseAttack(gameState:dict)->str:
    """Prompts a valid attack.

    Args:
        gameState (dict): User gamestate.

    Returns:
        str: Name of the selected attack.
    """
    res:str = ""
    availableAttacks = []
    outputs = []
    for atkName in gameState["unlockedAttacks"]:
        if gameState["equipped"]["weapon"] != None:
            if atkName in fetchItemFromName(gameState["equipped"]["weapon"])["possible attacks"]:
                availableAttacks += [atkName]
                outputs += ["You chose " + atkName]
            
        else:
            availableAttacks = ["Cute Punch"]
            outputs += ["You chose Cute Punch"]
            
    availableAttacks += ["Back"]
    outputs += [""]

    while res == "":
        printText("Choose an attack:\n") 
        i = getChoices(availableAttacks,outputs)

        atkName = availableAttacks[i] 
        if atkName != availableAttacks[-1]:
            attack = attacks[atkName]
            stamina = gameState["stamina"]
            mana = gameState["mana"]
            cost = attack["cost"] 

            if attack["kind"] == "phy": 
                if cost > stamina:
                    printText("You cannot use this attack because you don't have enough stamina. You can get some with the last option.\n")
                else:
                    gameState["stamina"] -= cost 
                    res = atkName

            elif attack["kind"] == "magic": 
                if cost > mana: 
                    printText("You cannot use this attack because you don't have enough mana. You can get some with the last option.\n")
                else: 
                    gameState["mana"] -= cost
                    res = atkName
        else:
            res = atkName

    return res
                
def chooseEnemies(nb_targets:int, enemies:int, atkName:str)->list: # I used prints and inputs, we will have to replace by our display functions. -- fixed
    # To do: change the color of the number of HP, which would become yellow, then red when the enemy loses health.
    """Allows to pick an enemy from possible choices while displaying each enemy's health.

    Args:
        nb_targets (int): How many targets are aimed by the attack.
        enemies (int): How many enemies there are.
        atkName (str): Name of the selected attack.

    Returns:
        list: List of possible targets.
    """
    res:list=[] 
    enemyChoicesStr:str = f"Who do you want to attack? You can attack {nb_targets} enemies with {atkName}. Here is the list of enemies:\n"
    nameCol:int = 0 #set specific column placements to avoid misalignment (prev version was buggy for long names so asked AI how to make smth dynamic basically)
    healthCol:int = 0
    for i in range(len(enemies)): #search for longest name from enemies
        if len(enemies[i]["name"]) > nameCol:
            nameCol = len(enemies[i]["name"])
        health:str = str(enemies[i]["health"]) + "/" + str(enemies[i]["maxHealth"]) #tentative builds HP stat thingy
        if len(health) > healthCol: #keeps farthest col (more spacing = more gud)
            healthCol = len(health)
    for i in range(len(enemies)):
        health:str = str(enemies[i]["health"]) + "/" + str(enemies[i]["maxHealth"]) #final build HP stat thingy
        enemyChoicesStr += padding(str(i+1) + " - " + enemies[i]["name"], nameCol + 6) #1
        enemyChoicesStr += "\033[2;32m" + padding("", healthCol - len(health)) + health + "\033[0m" + "\n"
    printText(enemyChoicesStr) 
    
    while len(res) < len(enemies) and len(res) < nb_targets:
        devMode = False
        lastInput:str = input("> ")
        isCorrectInput:bool = False
         
        for i in range(len(enemies)):
            if lastInput == str(i+1): 
                isCorrectInput = True
                if i not in res: 
                    res.append(i)
                else: 
                    res.remove(i) 
        if not isCorrectInput and devMode and 0 not in res:
            res.append(0)
         
        elif not isCorrectInput and not devMode:
            display("Invalid choice.") 
            printText(enemyChoicesStr) 

    return res


def selectionSort(aList:list ): # imported from the Internet because of time constraints.
    for i in range( len( aList ) ):
        least:int = i
        for k in range( i + 1 , len( aList ) ):
            if aList[k] < aList[least]:
                least:int = k

        swap( aList, least, i )

def swap( A, x:int, y:int ): # imported from the Internet because of time constraints.
    tmp = A[x]
    A[x] = A[y]
    A[y] = tmp


def playerAttack(gameState: dict, enemies: list[dict])->None:
    """Manages one turn of attacking of a fight
    Args:
        gameState (dict): The game state
        enemies (list[dict]): The list of enemies
    
    Returns:
        bool: True if the player attacked, False otherwise.
    """    
    atkName:str = chooseAttack(gameState)
    if atkName == "Back":
        res = False
    else:
        res = True
        res = True
        attack = attacks[atkName]
        targets:list = chooseEnemies(attack["nb_targets"],enemies,atkName)
        
        if attack["kind"]=="phy":
            atkStrength = gameState["phyStrength"]
            enemyKey = "phyDefense"
        elif attack["kind"]=="magic":
            atkStrength = gameState["magicStrength"]
            enemyKey = "magicDefense"
        
        selectionSort(targets) # avoid issues when the player attacks multiple enemies

        for k in range(len(targets)-1, -1, -1):
            i = targets[k]
            enemy = enemies[i]
            if hasIgnored(attack,"dodge") or random() > enemy["dodge"]:
                defense = enemy[enemyKey]
                if hasIgnored(attack,"defense"):
                    defense = 0
                damage = single_damage(atkStrength, defense, attack["damage"])
                if attack["kind"]=="phy" and "baseImmune" in enemy["specialAbilities"] and not hasIgnored(attack,"baseImmune"):
                    damage = 0
                enemy["health"] -= damage

                printText(f"You deal {damage} damage to {enemy["name"]} with {atkName}.\n")
                if enemy["health"] <= 0:
                    for drop in enemy["drop"]:
                        dropType:str = drop.get("type", "item")
                        dropChance:float = drop.get("chance", 1.0)
                        if dropChance >= 1.0 or random()<dropChance:
                            if dropType=="xp":
                                earnedXP:int=drop["amount"]
                                if earnedXP>0:
                                    gameState["XP"]+=earnedXP
                            elif dropType=="gold":
                                earnedGold:int = drop["amount"]
                                if earnedGold>0:
                                    gameState["gold"]+=earnedGold
                                    printText(f"{enemy['name']} dropped {earnedGold} gold.\n")
                            else:
                                itemName:str = drop["name"]
                                itemAmount:float = drop["amount"]
                                nbItemDropped:int = itemAmount.__floor__()
                                if itemAmount - itemAmount.__floor__() > random():
                                    nbItemDropped += 1
                                if nbItemDropped > 0:
                                    if fetchItemFromName(itemName)=={}: #guarding item so we don't get a crash at 2 AM if we have a non-repertoried item kind of thing (signed Justin, Justin Case)
                                        display(f"Wtf is a {itemName}??? Not in any item.py that I know!") 
                                    else: 
                                        changeAmountConsumables(gameState, fetchItemFromName(drop["name"])["kind"], itemName, nbItemDropped)
                                        printText(f"You got {nbItemDropped} {itemName} from {enemy['name']}.\n")
                    enemies.remove(enemy)
            else:
                printText(enemy["name"] + " has dodged your attack.\n")
    return res




def playerConsumable(gameState:dict, enemies:list, key:str="potion")->bool: #ex-playerScroll, generalization of playerPotion for optimal use with all consumables
    """Picks a consumable from available possibilities.

    Args:
        gameState (dict): User gameState.
        enemies (list): Target enemy used.
        key (str, optional): Key name for the consumable. Defaults to "potion".

    Returns:
        bool: _description_
    """
    consumableNames = []
    choices = []
    for consumable in gameState["consumables"][key]:
        consumableNames.append(consumable)
        choices.append(consumable + f" (you have {gameState["consumables"][key][consumable]} left)")
    choices.append("Back")
    
    printText(f"What {key} do you want to use?\n")
    i = getChoices(choices,(len(consumableNames)+1)*[""])
    if i == len(consumableNames):
        res = False
    else:
        chosenConsumableName = consumableNames[i]
        chosenConsumable = fetchItemFromName(chosenConsumableName)
        if list(chosenConsumable["use"].keys())[0] == "health":
            healedHP = appliedStat(gameState, chosenConsumable["use"]["health"])
            display(f"You healed {healedHP} with {chosenConsumableName}, you now have {gameState["health"]}/{gameState["maxHealth"]} HP.")

        elif list(chosenConsumable["use"].keys())[0] == "mana":
            earnedMana = appliedStat(gameState, chosenConsumable["use"]["mana"],"mana")
            display(f"You got {earnedMana} mana with {chosenConsumableName}, you now have {gameState["mana"]}/{gameState["maxMana"]} mana.")

        elif list(chosenConsumable["use"].keys())[0] == "stamina":
            earnedStamina = appliedStat(gameState, chosenConsumable["use"]["stamina"],"stamina")
            display(f"You got {earnedStamina} mana with {chosenConsumableName}, you now have {gameState["stamina"]}/{gameState["maxStamina"]} stamina.")

        else:
            print(f"Warning: effect {list(chosenConsumable["use"].keys())[0]} not implemented (from playerConsumable)")
        
        gameState["consumables"][key][chosenConsumableName] -= 1
        if gameState["consumables"][key][chosenConsumableName] == 0:
            gameState["consumables"][key].pop(chosenConsumableName)
        
        res = True
    return res


def changeStats(gameState:dict, formerWeapon:dict, newWeapon:dict):
    """Changes the weapon and the stats depending on the former and new weapons.

    Args:
        gameState (dict): The game state.
        formerWeapon (dict): The weapon the user had equipped.
        newWeapon (dict): The weapon the user will equip.
    """
    gameState["equipped"][newWeapon["slot"]] = newWeapon["name"]
    gameState["inventory"].remove(newWeapon["name"])
    if formerWeapon != {}:
        gameState["inventory"].append(formerWeapon)
    for stat in ["phyStrength","magicStrength", "phyDefense", "magicDefense","maxMana","maxStamina"]:
        if stat in newWeapon:
            gameState[stat] += newWeapon[stat]
        if stat in formerWeapon: #ah yes, such a perfectly balanced way to remove stats, with no exploits whatsoever! (hint: try swapping gear)
            gameState[stat] -= formerWeapon[stat]


def changeEquipment(gameState:dict)->None:
    """This function asks the user about what they want to change in their equipment and change it

    Args:
        gameState (dict): The game state
    """
    i = -1
    hasFinished:bool = False
    while not hasFinished:
        equippableItems = []
        if i == -1:
            printText("Here is what is currently equipped:\n")
            printText(f"Weapon: {gameState["equipped"]["weapon"]}\n")
            printText(f"Armor: {gameState["equipped"]["armor"]}\n")
            printText(f"Amulet: {gameState["equipped"]["amulet"]}\n")
            printText("What do you want to change?\n")
            i = getChoices(["My weapon", "My armor", "My amulet", "I'm done!"], [""]*4)
        
        if i == 0:
            for itemName in gameState["inventory"]:
                item = fetchItemFromName(itemName)
                if item["slot"] == "weapon":
                    equippableItems.append(item)
        
        elif i == 1:
            for item in gameState["inventory"]:
                item = fetchItemFromName(item)
                if item["slot"] == "armor":
                    equippableItems.append(item)

        elif i == 2:
            for item in gameState["inventory"]:
                item = fetchItemFromName(item)
                if item["slot"] == "amulet":
                    equippableItems.append(item)
        
        elif i == 3:
            hasFinished = True

        if not hasFinished:
            if len(equippableItems)>0:
                printText(f"What do you want to replace your current {equippableItems[0]["slot"]} with?\n")
                equippableItemNames = []
                outputs = []
                for item in equippableItems:
                    equippableItemNames.append(item["name"])
                    outputs.append("You equipped " + item["name"])
                equippableItemNames.append("Back")
                outputs.append("")
                userChoice = getChoices(equippableItemNames, outputs)

                if userChoice != len(equippableItems):
                    chosenItem = equippableItems[userChoice]
                    formerItem = gameState["equipped"][equippableItems[0]["slot"]]
                    if formerItem == None:
                        formerItem = {}
                    changeStats(gameState, formerItem, chosenItem)

                i = -1
            else:
                display(f"You don't have any {["weapon","armor","amulet"][i]} you can equip.")
                i = -1
    return None
                    

def playerTurn(gameState:dict, enemies:list, firstTurn:bool)->None:
    """Allows the player to pick from list of possible combat options.

    Args:
        gameState (dict): user gameState.
        enemies (list): list of possible target
        firstTurn (bool): checks whether fight is in turn #1
    """
    character(gameState)
    showBars(gameState,0)
    optionList = ["Attack", "Regen mana/stamina", "Use a potion","Read a scroll", "Change equipment", "Save game progress"]
    if gameState["consumables"]["scroll"] == dict():
        optionList.remove("Read a scroll")
    if gameState["consumables"]["potion"] == dict():
        optionList.remove("Use a potion")
    if not firstTurn:
        optionList.remove("Change equipment")
        optionList.remove("Save game progress")
    hasDoneSomething = False
    while not hasDoneSomething:
        i = getChoices(optionList, len(optionList)*[""])
        chosenOption = optionList[i]
        if chosenOption == "Attack":
            hasDoneSomething = playerAttack(gameState, enemies)
        elif chosenOption == "Regen mana/stamina":
            regen(gameState)
            hasDoneSomething = True
        elif chosenOption == "Use a potion":
            hasDoneSomething = playerConsumable(gameState, enemies, key="potion")
        elif chosenOption == "Read a scroll":
            hasDoneSomething = playerConsumable(gameState, enemies, key="scroll")
        elif chosenOption == "Change equipment":
            changeEquipment(gameState)
            optionList.remove("Change equipment")
        elif chosenOption == "Save game progress":
            saving=True
            isFull:bool=True
            targetSlot:int=maxSaves
            for slot in range(1,maxSaves+1):
                if not hasSavefile(slot) and isFull:
                    targetSlot=slot
                    isFull=False
            if isFull:
                printText("Slot capacity is full, so your last savefile will be overwritten. Would you like to proceed anyway?\n")
                if getChoices(["Overwrite savefile","Keep current"],["","Savefile was not overwritten."]) != 0: #idea: pick which savefile you want to overwrite
                    saving=False
            if saving:
                saveGame(gameState,targetSlot)
                display("Progress succesfully saved.")
                optionList.remove("Save game progress")
        else:
            print("Warning: that choice is not supported (from playerTurn)")
    return None
            


def enemyTurn(gameState:dict, enemy:dict):
    """Manages the turn of an enemy

    Args:
        gameState (dict): The game state.
        enemy (dict): The enemy that attacks.
    """
    attackIndex = randint(0,len(enemy["attacks"])-1)
    attack = enemy["attacks"][attackIndex]
    if not hasDodged(gameState):
        if attack["kind"] == "phy":
            damage = single_damage(enemy["phyStrength"], gameState["phyDefense"], attack["power"])
        elif attack["kind"] == "magic":
            damage = single_damage(enemy["magicStrength"], gameState["magicDefense"], attack["power"])
        else:
            print("Issue: attack kind is neither phy nor magic.")
        realDmg:int = appliedDmg(gameState, damage)
        display(f"{enemy["name"]} deals {damage} damage to you with {attack["name"]}.")
    else:
        display("You dodged your opponent's attack.")


def allyTurn(gameState:dict, enemies:dict):
    """Manages the turn of an ally of the player.

    Args:
        gameState (dict): The game state (where the ally dictionary is stocked).
        enemies (dict): The list of enemies.
    """
    ally:dict = gameState["ally"]
    targetIndex:int = randint(0,len(enemies)-1)
    enemy:dict = enemies[targetIndex]
    attack:dict = ally["attacks"][randint(0,len(ally["attacks"])-1)]

    if not hasDodged(gameState):
        if attack["kind"] == "phy":
            damage = single_damage(ally["phyStrength"], enemy["phyDefense"], attack["power"])
        elif attack["kind"] == "magic":
            damage = single_damage(ally["magicStrength"], enemy["magicDefense"], attack["power"])
        else:
            print("Issue: attack kind is neither phy nor magic.")

        realDmg:int = appliedDmg(enemy, damage)
        printText(f"{ally["name"]} deals {damage} damage to {enemy["name"]} with {attack["name"]}.\n")
    else:
        printText(f"{enemy["name"]} dodged {ally["name"]}'s attack.\n")


def combat(gameState: dict, enemies: list) -> bool:
    """Manages the whole combat.

    Args:
        gameState (dict): The game state
        enemy (list): The list of enemies

    Returns:
        bool: True for a victory, False for a defeat.
    """    
    res: bool = False
    firstTurn:bool = True
    startingXP: int = gameState["XP"]
    enemiesStr = ""
    for enemy in enemies:
        if enemiesStr != "":
            enemiesStr += ", "
        enemiesStr += enemy["name"]

    display(f"You start to fight {enemiesStr}.")
    display("You can save your game progress and change your equipment without using your turn for the first turn.")
    
    while len(enemies) > 0 and gameState["health"] > 0:
        playerTurn(gameState,enemies, firstTurn)
        if gameState["ally"] != None and len(enemies) > 0:
            allyTurn(gameState, enemies)
        firstTurn:bool = False
        for enemy in enemies:
            if "noAttack" not in enemy["specialAbilities"]:
                enemyTurn(gameState, enemy)
    
    if gameState["health"] > 0:
        res = True
        display(f"You won the combat against {enemiesStr}.")
        totalXP: int = gameState["XP"] - startingXP
        printText(f"You gained a total of {totalXP} XP.\n")
        newLevel: int = getLevel(gameState["XP"]) #handle levelUp
        if res and hasLeveledUp(gameState, newLevel):
            levelUp(gameState, newLevel)
            printText(f"Wowzers! You have reached level {newLevel}. Your health has been restored.\n")

        gameState["stamina"] += round(gameState["maxStamina"]/10) + 3 #regens stamina anyways
        gameState["mana"] += round(gameState["maxMana"]/10) + 3        
        if gameState["stamina"] > gameState["maxStamina"]:
            gameState["stamina"] = gameState["maxStamina"]
        if gameState["mana"] > gameState["maxMana"]:
            gameState["mana"] = gameState["maxMana"]
        showBar(gameState)
        print()
    elif gameState["health"] <= 0:
        display(f"You died to {enemiesStr}.")
        
    return res


def hasDodged(target:dict)->bool:
    """Whether or not the player or an enemy will dodge an attack.

    Args:
        target (dict): The player / enemy that get attacked and may dodge.

    Returns:
        bool: True if dodged, False otherwise.
    """
    """returns True/false"""
    res:bool=False
    if random() < target["dodge"]: # Seems more simple to me
        res = True
    target["lastHit"] = 0
    target["lastMissed"] = res
    return res


def appliedDmg(target:dict, amount:int)->int:
    """Applies amount damages to the target while handling edge cases.

    Args:
        target (dict): The target of an attack
        amount (int): The amount of damage taken.

    Returns:
        int: The amount of damage actually applied
    """
    applied:int = amount
    if applied<0:
        applied = 0  
    target["health"] = target["health"] - applied
    if target["health"]<0:
        target["health"] = 0
    target["lastHit"] = applied
    target["lastMissed"] = False #used to print dodge in ascii, not implemented yet in this early release.
    return applied


def appliedStat(target:dict, amount:int, stat:str="health")->int:
    """Applies a quantity to any stat that you have (usually positively).

    Args:
        target (dict): who you want to apply stat to
        amount (int): how much you stat you want
        stat (str, optional): which stat?. Defaults to "health".

    Returns:
        int: _description_
    """
    statBefore = target[stat]
    target[stat] +=  amount
    if target[stat] > target[f"max{stat.capitalize()}"]:
        target[stat] = target[f"max{stat.capitalize()}"]
    return target[stat] - statBefore

def regen(gameState:dict):
    """Regens mana or stamina (depending on the class) if the user chose to use their turn for this. Very spacially optimized btw.

    Args:
        gameState (dict): The game state.
    """  
    keys:dict={"stamina":4,"mana":4} #init to 4 so I can save a condition and also to avoid div by 0 (signé Justin Case)
    keyGain:list=[]

    if gameState["class"] == "knight":
        keys["mana"]=5 #fraction of mana that's restored
    elif gameState["class"] == "wizard":
        keys["stamina"]=5

    for key in keys: #so I can make a single loop and avoid repeating code
        keyGain.append(round(gameState[f"max{key.capitalize()}"]/keys[key])+1)
        gameState[key] += keyGain[-1]
        if gameState[key] > gameState[f"max{key.capitalize()}"]:
            gameState[key] = gameState[f"max{key.capitalize()}"]
    display(f"You gained {keyGain[0]} stamina and {keyGain[1]} mana.")


def applyTempStat(gameState:dict, stat:str="health", amount:int=0, addEffect:bool=True)->None:
    """Temp change a stat. Changes associated baseStat when ceiling is changed (ie: if maxHealth is divided, so is health)

    Args:
        gameState (dict): User gameState
        stat (str, optional): Which stat to change. Defaults to "health".
        amount (int, optional): How much to add, negative to lower it. Defaults to 0.
        addEffect (bool, optional): use True to apply statChange and False to reset. Defaults to True.
    """
    baseStat:str = stat
    if stat not in gameState["tempStatModifier"]: #add entry for new stat
        gameState["tempStatModifier"][stat] = 0
    if stat[:3]=="max": #fetching stat from maxStat
        baseStat = stat[3:].lower()
    if addEffect:
        gameState["tempStatModifier"][stat] += amount
        gameState[stat] += amount
        if gameState[baseStat] > gameState[stat]: #adjust ceiling
            gameState[baseStat] = gameState[stat]
    else:
        gameState[stat] -= gameState["tempStatModifier"][stat]
        gameState["tempStatModifier"][stat] = 0
    return None