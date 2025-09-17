class TreasureChest:
    #Private attribute: string
    #Private answer: Integer
    #Private points: Integer
    
    def __init__(self, qp, ans, pts): #data
        self.__question = qp
        self.__answer = ans
        self.__points = pts
    

arrayTreasure = [] #this is of TYPE TrasureChest

def readData():
    try:
        file = open("TreasureChestData.txt", "r")
        data = file.readline().strip()
        
        while(data != ""):
            
            qs = data
            data = file.readline().strip()
            ans = data
            data = file.readline().strip()
            pts = data
            
            arrayTreasure.append(TreasureChest(qs, ans, pts))
            data = file.readline().strip()
            
        file.close()
    except IOError:
        print("Couldn't the file in the directory")

readData()

