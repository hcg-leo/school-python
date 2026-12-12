phrase = input("Enter a phrase ")
letter = input("Enter a letter ")
index = 0
found = False
length = len(phrase)
while index < length and found == False:
    if phrase[index].upper() == letter.upper():
        found = True
    else:
        index = index + 1
if found == True:
    print(f"{letter} first appears at position {index}")
else:
    print(f"{letter} does not appears at position in {phrase}")
