#attempting to create and manage savefiles

import inspect
import json
import os

maxSaves:int = 1 #currently allow 1 savefile only, should be customizable
saveVersion:int = 1
totalPages:int = 52

def pathToSlot(slotNumber:int=1)->str:
    pathToOUTILS = os.path.dirname(os.path.abspath(__file__))

    res:str=os.path.join(pathToOUTILS,f"save{slotNumber}.json")
    return res

def saveGame(gameState:dict,slotNumber:int=1,page:int=1)->bool:
    res:bool=False
    if slotNumber >= 1 and slotNumber <= maxSaves:
        content:dict = {"version":saveVersion,"page":page,"total":totalPages,"gameState":gameState}
        with open(pathToSlot(slotNumber),"w") as file:
            json.dump(content,file,indent=2)
        res=True
    return res