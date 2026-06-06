from colorama import Fore
from math import *
print(Fore.GREEN+"#### Smart calculator ####")
h=list()
r=0
o=input("Do You Want To Calculate(YES OR NO):")
while o=="YES":
    try:
        print()
        print(Fore.RED+"OPERATORS CHOICE")
        print(Fore.BLACK+"1.ADDITION")
        print(Fore.BLACK+"2.SUBRACTION")
        print(Fore.BLACK+"3.MULTIPLICATION")
        print(Fore.BLACK+"4.DIVISION")
        print(Fore.BLACK+"5.SQUARE ROOT")
        print(Fore.BLACK+"6.EXPONENT")
        print(Fore.BLACK+"7.SCIENTIFIC CALCULATION")
        print(Fore.BLACK+"8.HISTORY OF CALCULATION")
        print(Fore.BLACK+"9.EXIT")
        
        c=int(input(Fore.BLUE+"Enter your choice:"))
        if c==1:
            a=float(input(Fore.CYAN+"Enter number 1:"))
            b=float(input(Fore.CYAN+"Enter number 2:"))
            r=a+b
            h.append(f"{a}+{b}={r}")
            print(Fore.YELLOW+"ANSWER:",r)
        elif c==2:
           a=float(input(Fore.CYAN+"Enter number 1:"))
           b=float(input(Fore.CYAN+"Enter number 2:"))
           r=a-b
           h.append(f"{a}-{b}={r}")
           print(Fore.YELLOW+"ANSWER:",r)
        elif c==3:
           a=float(input(Fore.CYAN+"Enter number 1:"))
           b=float(input(Fore.CYAN+"Enter number 2:"))
           r=a*b
           h.append(f"{a}x{b}={r}")
           print(Fore.YELLOW+"ANSWER:",r)
        elif c==4:
            a=float(input(Fore.CYAN+"Enter number 1:"))
            b=float(input(Fore.CYAN+"Enter number 2:"))
            if b==0:
                print(Fore.MAGENTA+"ZERO DIVISION ERROR")
            else:
                r=a/b
                h.append(f"{a}/{b}={r}")
                print(Fore.YELLOW+"ANSWER:",r)
        elif c==5:
            a=float(input(Fore.CYAN+"Enter number 1:"))
            b=float(input(Fore.CYAN+"Enter number 2:"))
            r=math.sqrt(a)
            print(Fore.YELLOW+"ANSWER OF ",a,":",r)
            h.append(f"{a}^2={r}")
            r=math.sqrt(b)
            print(Fore.YELLOW+"ANSWER OF ",b,":",r)
            h.append(f"{b}^2={r}")
        elif c==6:
            a=float(input(Fore.CYAN+"Enter number 1:"))
            b=float(input(Fore.CYAN+"Enter number 2:"))
            print(Fore.YELLOW+"BASE:",a)
            print(Fore.YELLOW+"POWER:",b)
            r=a**b
            h.append(f"{a}^{b}={r}")
            print(Fore.YELLOW+"ANSWER:",r)
        elif c==7:
            a=int(input(Fore.CYAN+"Enter angle value:"))
            b=int(input(Fore.CYAN+"Enter a value to find its log value:"))
            print(Fore.YELLOW+"ANSWER:")
            print(Fore.YELLOW+"Sin of ",a,":",sin(a))
            print(Fore.YELLOW+"Cos of ",a,":",cos(a))
            print(Fore.YELLOW+"Tan of ",a,":",tan(a))
            print(Fore.YELLOW+"Log of",b,":",log(b))
            h.append(f"Sin of {a}:{sin(a)}")
            h.append(f"Cos of {a}:{cos(a)}")
            h.append(f"Tan of {a}:{tan(a)}")
            h.append(f"Log of{b}:{log(b)}")
        elif c==8:
            print(Fore.WHITE+"HISTORY....")
            for i in h:
                print(i)
        elif c==9:
            print(Fore.MAGENTA+"PROGRAMME IS OVER")
            break
        else:
            print(Fore.BLACK+"INVALID CHOICE")
    except:
        print(Fore.RED+"INVALID INPUT")
    
