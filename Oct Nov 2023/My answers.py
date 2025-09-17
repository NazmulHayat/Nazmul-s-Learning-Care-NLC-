##Question 1ai

StackVowel = []         #Array declared as type string
StackConsonant = []     #Array declared as type string


##Question 1aii

global VowelTop
global ConsonantTop

VowelTop = 0            #Variable declared as type Integer
ConsonantTop = 0        #Variable declared as type Integer




##Question 1bi

def PushData(letter):
    
    global VowelTop
    global ConsonantTop
    
    if letter=="a" or letter=="e" or letter=="i" or letter=="o" or letter=="u":
        if VowelTop == 100:
            print("No more space for vowels")
        else:
            StackVowel.append(letter)
            VowelTop += 1
    else:
        if ConsonantTop == 100:
            print("No more space for consonants")
        else:
            StackConsonant.append(letter)
            ConsonantTop += 1





##Question 1bii

def ReadData():
    try:
        file=open("StackData.txt", "r")
        
        for i in file:
             
             PushData(i.strip())
            
        file.close()
    except IOError:
        print("File not found :(")



        


#Question 1c:

def PopVowel():
    global VowelTop

    if VowelTop-1 >= 0:
        ReturnData = StackVowel[VowelTop-1]
        VowelTop -=1
        return(ReturnData)
    else:
         return("No data")



def PopConsonant():
    global ConsonantTop

    if ConsonantTop-1 >= 0:
        
         ReturnData = StackConsonant[ConsonantTop-1]
         ConsonantTop -=1
         return(ReturnData)
    else:
         return("No data")





#Question 1d:


ReadData()


finaldata = ""    #Variable declared as type String
count = 0         #Variable declared as type Integer
output = ""       #Variable declared as type String

while count != 5:
    
    data= input("Do you want a vowel or consonant? ")
    

    if data=="vowel":
        output = PopVowel()
        if output != "No data":
            count += 1
            finaldata = finaldata + output
        else:
            
            print("No more vowels")
            
    elif data=="consonant":
        output = PopConsonant()
        if output != "No data":
            count += 1
            finaldata = finaldata + output
        else:
            print("No more consonants")


print(finaldata)


                




























































        
            
