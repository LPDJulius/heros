from time import sleep
speed:float=0 #recommended default is 0.015, set to 0 for debugging/disabling animations

def printText(text:str)->None:
    """Prints a text by printing its letters one by one.

    Args:
        text (str): The text to be printed.
    """    
    pacing:float = speed
    if len(text)>0:
        pacing = min(pacing, 1/len(text)) #sets speed at the min between normal faster long text speed
    for char in text:
        print(char, end="", flush=True)
        sleep(pacing)
        if char=="." or char=="!" or char=="?": # add pauses after punctuation
            sleep(speed/3)
        elif char=="," or char==";":
            sleep(speed/5)

def display(text:str)->str:
    """Prints a text by printing its letters one by one and waits for the user to press enter to continue.

    Args:
        text (str): The text to be printed.
    """    
    printText(text) #reuse and recycle, friends
    return pause() #allows user input for a more immersive xp

def pause() -> None:
    """Makes a pause where the user need to press enter.
    This function was made for clarity when reading.
    """    
    input() #grand old simple imput, nothing to see here tbh

def getAnswer(text: str) -> str:
    """Asks something to the user and return the answer.

    Args:
        text (str): The question printed.

    Returns:
        str: The user input.
    """    
    
    printText(text+"\n")
    sleep(20*speed)
    return input("> ") #avoid skipping inputs/swallowing enters


def getChoices(choiceList:list,outputs:list, default:int = -1)->int: # NB: choiceList could've also been a list of a list (ie: choiceList=[["Q1","A1"],["Q2","A2"]] and called with choiceList[0][0]), though for practical reasons (we've built it this way, so to avoid changing every page for no good reason, it was kept this way)
    """Asks something to the user, prints an answer and returns which option the user chose. 

    Args:
        choiceList (list): The list of the different choices, stored as strings
        outputs (list): The different prints possible corresponding to each possibility
        default (int): The default choice, in case the user enters an incorrect input

    Returns:
        int: The index of the choice the user made.
    """    
    res:int=-1 #int from the start = good practice for handling specific cases
    strChoices:str=""
    for i in range(len(choiceList)): #loops through all possible options and prints them in an indexed fashion
        if i != 0:
            strChoices += "     "
        strChoices += str(i+1) + " - " + str(choiceList[i])

    while res == -1: #loops through user choices for as long as they have not entered a valid input
        res = default #allows bypassing the loop when default is set to 0, mainly used for debugging purposes
        userChoice = getAnswer(strChoices)
        
        for i in range(len(choiceList)):
            if userChoice == str(i+1):
                res=i
        if res == -1:
            printText("Invalid choice.\n")
        else:
            printText(outputs[res])
            if outputs[res] != "":
                print()
    return res
