# Have at least 1 uppercase character
# Have at least 1 lowercase character
# Have at least 1 number
# Have at least 8 characters

pas=0
a=0
def len_check(pas):
    if len(pas)>=8:
        return True
def upper_check(pas):
    for i in pas:
        if i.isupper():
            return True 
def lower_check(pas):
    for i in pas:
        if i.islower():
            return True
def num_check(pas):
    for i in pas:
        if i.isdigit():
            return True
while True:
    pas = input('Enter your password: ')
    if   len_check(pas):
        a+=1
    else:
        print('your password should have at least 8 characters')
    if  upper_check(pas):
        a+=1
    else:
        print('your password should have at least 1 uppercase character')
    if  lower_check(pas):
        a+=1
    else:
        print('your password should have at least 1 lowercase character')
    if num_check(pas):
        a+=1
    else:
        print('your password should have at least 1 number')
    print(a)
    if a == 4:
        print('Safe')
        break
    elif a == 3:
        print('Intermediate')
    else:
        print('Dangerous')
pas2=input('Enter your password again: ')
while pas != pas2:
    pas2=input('Enter your password again: ')
print("pass")
