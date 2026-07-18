import sys
from pyfiglet import Figlet
from random import *
figlet=Figlet()
q=figlet.getFonts()
if len(sys.argv)==2:
    sys.exit('Invalid Input')
elif len(sys.argv)==3 and (sys.argv[1] not in ['-f','--font'] or sys.argv[2] not in q):
    sys.exit('Invalid Input')
text=input('Enter Text:')
if len(sys.argv)==1:
    s=random.choice(q)
    figlet.setFont(font=s)
    print(figlet.renderText(text))
    sys.exit()
elif len(sys.argv)==3:
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(text))
