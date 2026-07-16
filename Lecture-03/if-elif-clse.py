inchar = input("input one character: ")
if inchar >= 'A' and inchar <= 'Z':
    print("you input an upper case letter" ,inchar)
elif inchar >= 'a' and inchar <= 'z':
    print("You input a lower case letter.", inchar)
elif inchar >= '0' and inchar <= '9':
    print("You input a number.", inchar)
else:
    print("It's not a letter or a number.", inchar)