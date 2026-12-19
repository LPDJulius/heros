#attempting to create and manage savefiles

import inspect
import json
import os

maxSaves:int = 1 #currently allow 1 savefile only, should be customizable
saveVersion:int = 1
totalPages:int = 52

def pathToSlot(slotNumber:int=1)->str:
    pathToOUTILS = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(pathToOUTILS,f"save{slotNumber}.json")

def savefileDesc(savefile:dict)->str:
    return f"Level {savefile["gameState"]["level"]} {savefile["gameState"]["class"].capitalize()}, page {savefile["page"]}/{savefile.get("total",totalPages)}"

def saveGame(gameState:dict,slotNumber:int=1,page:int=1)->bool:
    res:bool=False
    if 1 <= slotNumber <= maxSaves:
        content:dict = {"version":saveVersion,"page":page,"total":totalPages,"gameState":gameState}
        with open(pathToSlot(slotNumber),"w") as file:
            json.dump(content,file,indent=2)
        res=True
    return res

def loadSave(slotNumber:int=1)->dict:
    res:dict={}
    if hasSavefile(slotNumber):
        with open(pathToSlot(slotNumber),"r") as file:
            content:dict = json.load(file)
        if "gameState" in content and "page" in content: #double-checking for Justin
            res=content
    return res

def deleteSave(slotNumber:int=1)->bool:
    res:bool=False
    if hasSavefile(slotNumber):
        os.remove(pathToSlot(slotNumber))
        res=True
    return res

def hasSavefile(slotNumber:int=1)->bool:
    res:bool=False
    if 1 <= slotNumber <= maxSaves:
        if os.path.isfile(pathToSlot(slotNumber)):
            res=True
    return res
