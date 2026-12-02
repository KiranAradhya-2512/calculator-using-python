def addition(a,b):
    print()
    return a + b

def subtraction(a,b):
    print()
    return a - b

def multiplication(a,b):
    print()
    return a * b

def division(a,b):
    if b== 0:
        print()
        return 'invalid'
    else:
        print()
        return a / b
        


def select(a,b):
    if (a.count('-')<=1 and b.count('-')<=1) and (a.count('.')<=1 and b.count('.')<=1) and (a.startswith('-') or '-' not in a) and(b.startswith('-') or '-' not in b):
        if a.replace('-','').replace('.','').isdigit() and b.replace('-','').replace('.','').isdigit():
            a = float(a)
            b = float(b)
        else:
            print()
            print("INVALID")
            return    
    else:
        print()
        print("INVALID")
        return
    global s
    s = input('ADDITION=1 \n SUBTRACTION=2 \n MULTIPLICATION=3 \n DIVISION=4 \n CHOOSE AN OPERATOR (1/2/3/4):')
    if s == '1':
        print(addition(a,b))
        
    elif s == '2':
        print(subtraction(a,b))
        
    elif s == '3':
        print(multiplication(a,b))
        
    elif s == '4':
        print(division(a,b))
        
    else:
        print('CHOOSE CORRECT OPERATOR:')
        return

print(' ===============================================================================================')
print('|                    THIS IS A CALCULATOR WHICH PERFORMS ONLY ON TWO NUMBERS                    |')
print(' ===============================================================================================')

while True:
    print()
    num1=input('ENTER FIRST NUMBER:')
    print()
    num2=input('ENTER SECOND NUMBER:')
    print()
    
    select(num1,num2)
    print()
    ch = input('DO YOU STILL WANT TO CONTINUE (Y/N):')
    if ch.strip().lower() in ("n", "no"):
        print()
        print('     -----------    ')
        print('    | ThAnK yOu |   ')
        print('     -----------    ')
        break
    elif ch.strip().lower() in ("y", "yes"):
        True
    else:
        print('INVALID')
        break
