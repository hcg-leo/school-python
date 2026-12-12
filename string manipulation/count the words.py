phrase = input("Enter a sentence ")
index = 0
count = 1
length = len(phrase)
while index < length:
    if phrase[index] == " ":
        count = count + 1
        index = index + 1
    else:
        index = index + 1
print(f"There are {count} words")
