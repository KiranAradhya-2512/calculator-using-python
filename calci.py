def addition(a,b):
    return a + b

def subtraction(a,b):
    return a - b

def multiplication(a,b):
    return a * b

def division(a,b):
    if b== 0:
        return 'invalid'
    else:
        return a / b
        


def select(a,b):
    if (a.count('-')<=1 and b.count('-')<=1) and (a.count('.')<=1 and b.count('.')<=1) and (a.startswith('-') or '-' not in a) and(b.startswith('-') or '-' not in b):
        if a.replace('-','').replace('.','').isdigit() and b.replace('-','').replace('.','').isdigit():
            a = float(a)
            b = float(b)
        else:
            print("invalid")
            return    
    else:
        print("invalid")
        return
    global s
    s = input('addition=1 \n subtraction=2 \n multiplication=3 \n division=4 \n choose an operator (1/2/3/4):')
    if s == '1':
        print(addition(a,b))
        
    elif s == '2':
        print(subtraction(a,b))
        
    elif s == '3':
        print(multiplication(a,b))
        
    elif s == '4':
        print(division(a,b))
        
    else:
        print('choose correct operator:')
        return

while True:
    
    num1=input('Enter a first number:')
    num2=input('Enter a second number:')
    select(num1,num2)
    ch = input('Do you still want to continue (Y/N):')
    if ch.strip().lower() in ("n", "no"):
        print()
        print('     -----------    ')
        print('    | thank you |   ')
        print('     -----------    ')
        break
    elif ch.strip().lower() in ("y", "yes"):
        True
    else:
        print('Invalid')
        break
