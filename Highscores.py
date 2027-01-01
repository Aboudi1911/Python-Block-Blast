#Initialise values
import csv
from pathlib import Path
from dataclasses import dataclass
from WebInput import viewWeb

#Kept next to the code, wherever the game is started from
SCORES_FILE = Path(__file__).with_name("scores.csv")

@dataclass
class highscores:
    user: str = None
    score: int = 0
    
def readFile(): #FR11: Retrieve scores from CSV file
    scoresArray = [highscores()]
    #Will attempt to open the file
    try:
        with open(SCORES_FILE, "r", newline="", encoding="utf-8") as readfile:
            for items in csv.reader(readfile):
                if len(items) == 2:
                    scoresArray.append(highscores(user=items[0], score=int(items[1])))

    #If file isn't found, it creates a new file
    except FileNotFoundError:
        open(SCORES_FILE, "w").close()
    
    return scoresArray

def saveFile(scoresArray): #FR11: Store scores in CSV file
    #FR12: Only keep the top 10 scores
    scoresArray = [score for score in scoresArray if score.user is not None][:10]

    with open(SCORES_FILE, "w", newline="", encoding="utf-8") as writefile:
        writer = csv.writer(writefile)
        for score in scoresArray:
            writer.writerow([score.user, score.score])

def insertionSort(scoresArray): #FR10: Sort high scores using insertion sort
    n = len(scoresArray)
    if n <= 1:
        return scoresArray
    for loop in range(1, n):
        key = scoresArray[loop]
        pos = loop-1
        while pos >= 0 and key.score > scoresArray[pos].score:
            scoresArray[pos+1] = scoresArray[pos]
            pos -= 1
        scoresArray[pos+1] = key
    return scoresArray

def webMain(): #FR13: Opens web browser to display list
    array = readFile()
    viewWeb(array)

def checkDuplicates(scoresArray, name, points): #Keep one score per name. If the
    #old score is higher return False, otherwise remove it to make way for the new one.
    valid = True
    foundGreater = False
    for loop in range(len(scoresArray)):
        if scoresArray[loop].user == name:
            if scoresArray[loop].score > points:
                valid = False
            else:
                foundGreater = True
                duplicateIndex = loop

    if foundGreater:
        scoresArray.pop(duplicateIndex)
    return valid, scoresArray

def highscoresMain(name, points): #Main procedure
    scoresArray = readFile()
    valid, scoresArray = checkDuplicates(scoresArray, name, points)
    #Add the score to the file unless this name already has a higher one
    if valid:
        currentRecord = highscores(user=str(name), score=int(points))
        scoresArray.append(currentRecord)
        scoresArray = insertionSort(scoresArray)
        saveFile(scoresArray)
    webMain()

