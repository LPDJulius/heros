from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page26(gameState: dict) -> int:
    res: int = 27                  # par défaut : cas non prévu
    enemyList = [enemy_dict["shadow"]["legendary"].copy()]

    display("Time to shine!")

    hasWon:bool = combat(gameState, enemyList)
    if hasWon:
        display("Congratulations, you have angered the Dev Gods!")
        display("You are now cursed with Rabies. Your HP has been divided by 2.")

        gameState["tempStatModifier"]["health"]=-gameState["health"]//2
        gameState["tempStatModifier"]["maxHealth"]=-gameState["maxHealth"]//2
    elif not hasWon:
        res=-1

    return res
