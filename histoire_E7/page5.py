from ASCII.ascii_door import ascii_door
from OUTILS.display import *


def page5(gameState: dict)->int:
    res:int = 6
    ascii_door()

    display("You can smell the humidity of the cave (..or is it blood?) Welp, guess there's NO WAY BACK now.")
    return res