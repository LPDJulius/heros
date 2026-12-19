from OUTILS.enemy import enemy_dict
from OUTILS.combat import combat
from OUTILS.display import *

def page52(gameState: dict) -> int:
    res: int = 0                # par défaut : cas non prévu
    
    display("Fin.")

    #fin-credits()

    display("...")
    display("Dev Gods: Well, if you'll still here, it means that you've made it all the way.")
    display("Dev Gods: Congratulations on cheating your way through this perfectly balanced game!")
    display("Dev Gods: First of all, we would like to thank H.P. Barmario (alias Morfina) for the amazing wizards ASCII art! Doesn't it look so cool?")
    display("Dev Gods: If you're interested, you can check out his art and more over at www.asciiart.eu")
    display("Dev Gods: Then, of course, comes you, the player. Big shout out to you for sticking through the whole game, hope you had a good time!")
    display("Dev Gods: And of course, we can't leave without mentioning AI (I call it Alibaba Intelligence), which wasn't particularly good at making animations. Sorry robots, human art still better.")
    display("Dev Gods: See you next time!")
    return res