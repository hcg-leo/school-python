phrase = input("Enter a phrase ")
index = 0
length = len(phrase)
no_index = 0
no_count = 0
count = 0
number = "123456789"
while index < length:
    while no_index < 9:
        if phrase[index] == number[no_index]:
            no_count = no_count + 1
            no_index = no_index + 1
        else:
            no_index = no_index + 1

print(no_count)
