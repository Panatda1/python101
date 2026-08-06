def is_armstrong(numbers):
    s = str(numbers)
    digits = len(s)
    totle = 0
    
    for d in s:
        totle += int(d)**digits
        
    return totle == numbers
print(is_armstrong(153)) #ture
print(is_armstrong(9474)) #ture
print(is_armstrong(123)) #false
