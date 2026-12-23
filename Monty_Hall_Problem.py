from random import*
a = 10000
withs = 0
ws = 0
while(a>0):
  a = a-1
  right_door = randint(2,3)
  your_choice = randint(2,3)
  switch = randint(1,2)
  if your_choice==2:
    if right_door==2:
      if switch==2:
        ws = ws+1
    elif right_door==3:
       if switch==1:
        withs = withs+1
  elif your_choice==3:
    if right_door==2:
      if switch==1:
        withs = withs+1
    elif right_door==3:
      if switch==2:
        ws = ws+1

x= str(withs/10000*100)+"%"
y= str(ws/10000*100)+"%"


print(x)
print(y)
