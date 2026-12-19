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

def saveGame(gameState:dict,slotNumber:int=1,page:int=-1)->bool:
    res:bool=False
    if page < 0: #saves currentPage if default value, doesn't if a specific one is entered.
        page = currentPage() 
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

def currentPage() -> int: #I didn't make this, but apparently there's this thing called frames that give info on the function called (and also their parents using f_back!)...
    frame = inspect.currentframe() #...this is useful as it allows to then fetch the name of the page which called the function which called the function blablabla.. recursively until we get to this one
    while frame != None:
        name:str = frame.f_code.co_name #f_code gets the compiled code of the object, and running .co_name on top allow to get the name of the calling function
        if name[:4] == "page" and name[4:].isdigit():
            res = int(name[4:])
        frame = frame.f_back #basically going up the function parents until we get to the page that made the first call, kinda cool
    return res