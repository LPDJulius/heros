from OUTILS.display import *

def page1(gameState: dict) -> int:
    res: int = -2                  # par défaut : cas non prévu
    skipToSavedPage:int=gameState.pop("page",1) #save page here and delete with fallback to page1 avoiding crash
    if skipToSavedPage>1:
        return skipToSavedPage #yeahh gonna have to use a return for this one, would look very ugly otherwise

    display("As you walk towards your first dungeon, you find a hooded figure next to the entrance, staring at you.")
    display("Dungeon Master: " + gameState["name"] + ", is it?")
    display("Dungeon Master: " + gameState["class"] + ", level " + str(gameState["level"]) + ".")
    display(f"You have {gameState["health"]} health and {gameState["maxStorage"]} inventory slots.")
    display("Dungeon Master: the cave door is behind me.")
    display("Dungeon Master: are you new here? (Press Enter to show options.)")
    choice:int=getChoices(["Yep!","Nah, let me cook"],["Dungeon Master: I'm sure you'll be fine. There's a Jelly Cube a few steps eastward, so you'll be able to test yourself there anyway.","Dungeon Master: your funeral. Or theirs."])
#fix so it doesn't give money over and over again if invalid choice -- fixed

    # gives money only if user skips the tutorial (else, will be given after) -- outdated, gives money in any case now as the tutorial has been incorporated into the game (this is why pages 2 and 3 are gone)
    if choice==1 or choice==0:
        gameState["gold"] += 10
        display("Dungeon Master: here, take these with you. They might be helpful in the future.")
        display(f"You now have {gameState["gold"]} gold.")
        res=4

    return res