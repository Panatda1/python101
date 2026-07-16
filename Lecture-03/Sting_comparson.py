# program to compare the strings"mary" and "mark"
# Define the strings
string1 = "mary"
string2 = "mark"
# Compare the strings for equality
if string1 == string2:
    print(f'"{string1}" and "{string2}" are equal.')
else:
    print(f'"{string1}" and "{string2}" are not equal.')
    #Lexicographical comparison
    if string1 < string2:
        print(f'"{string1}" comes before "{string2}" lexicographically.')
