"""
second version:
user entering a word (no special characters yet),
converting it into binary

only enter lowercase words,
didn't fix the uppercase yet
"""
def convert(letter):
    letter = letter.lower() #if uppercase, i convert it to lowercase because the "or" function is not working with me
    if letter == "a":
        return("00001")
    elif letter == "b":
        return("00010")
    elif letter == "c":
        return("00011")
    elif letter == "d":
        return("00100")
    elif letter == "e":
        return("00101")
    elif letter == "f":
        return("00110")
    elif letter == "g":
        return("00111")
    elif letter == "h":
        return("01000")
    elif letter == "i":
        return("01001")
    elif letter == "j":
        return("01010")
    elif letter == "k":
        return("01011")
    elif letter == "l":
        return("01100")
    elif letter == "m":
        return("01101")
    elif letter == "n":
        return("01110")
    elif letter == "o":
        return("01111")
    elif letter == "p":
        return("10000")
    elif letter == "q":
        return("10001")
    elif letter == "r":
        return("10010")
    elif letter == "s":
        return("10011")
    elif letter == "t":
        return("10100")
    elif letter == "u":
        return("10101")
    elif letter == "v":
        return("10110")
    elif letter == "w":
        return("10111")
    elif letter == "x":
        return("11000")
    elif letter == "y":
        return("11001")
    elif letter == "z":
        return("11010") #this is z
    else:
        return("_ _ _ _ _")
    

#marxes = ['Groucho', 'Chico', 'Harpo']
#print(marxes[0])
# >>> Groucho
        
# //// main program ////

userInput = input("Enter a word: ")
userList = list(userInput) #converting the string input into a list

#a loop to go through each letter in the word
print(f"The length of your word is: {len(userList)}")
print("\n"+" === Binary Conversion === ")
counter = 0
newList = []

#this loop goes through each letter of THAT string input intoa list
while counter <= len(userList)-1: #had to subtract 1 to fix the length. forgot if len starts at 0 or 1 cuz the while loop needs to be corrected
    letterList = userList[counter] #getting index from list from counter
    if letterList == letterList.lower():
        letterA = convert(letterList)#calling function to get the convert
        letterA = "011"+letterA #011 is lowercase
        newList.append(letterA) #appending into a a new list for organizing
        counter += 1 #counter increase by 1
    elif letterList == letterList.upper():
        letterA = convert(letterList)
        letterA = "010"+letterA #010 is Uppercase
        newList.append(letterA) #appending into a a new list for organizing
        counter += 1 #counter increase by 1
        
#after loop is done
#printing each index with space in between

x = 0 #counter 
while x <= len(newList)-1:
    print(newList[x])
    x += 1


print("\n"+"Loop is done!")#checks if the loop is done
