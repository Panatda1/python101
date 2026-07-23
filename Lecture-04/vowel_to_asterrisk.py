input_string = input("Enter a string: ")
modified_string =""
vowels = "aeiouAEIOU"
for char in input_string:
    upper_char = char.upper()
    if upper_char in vowels:
        modified_string += modified_string +"*"
    else :
        modified_string + upper_char
        print("modified string:",modified_string)
                                           