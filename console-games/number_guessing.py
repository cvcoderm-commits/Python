import random
print("")
print("***************************************")
print("|        let's make money             |")
print("| let's play playing guse number game |")
print("***************************************")

for i in range(4):
  amt=100
  amt1=100
  gn=random.randint(0,9)
  print("Player 1:")
  p1=eval(input("guess a number between 0 to 9 "))
  print("")
  print("Player 2 : ")
  p2=eval(input("guess a number between 0 to 9 "))

  if p1>=0:
    if p1==gn : 
      amt=amt*10
    elif p1>gn:
      amt=amt-(amt*0.50)
    elif p1<gn:
      amt=amt-(amt*0.25)
  else:
    print("plese enter velid numer")

  if p2>=0:
    if p2==gn :
      amt1=amt1*10
    elif p2>gn:
      amt1=amt1-(amt1*0.50)
    elif p2<gn:
      amt1=amt1-(amt1*0.25)
  else:
    print("plese enter velid numer")

  print("")
  print("System Generated number = ",gn)
  print("Player 1 Guess Number = ",p1)
  print("Player 2 Guess Number = ",p2)
  print("")
  print("*****")
  print("Player 1 Winning Amount ↓⇓⇩")
  print(amt)
  print("*****")
  print("")
  print("*****")
  print("Player 2 Winning Amount ↓⇓⇩ ")
  print(amt1)
  print("*****")
  print("\n"*5)