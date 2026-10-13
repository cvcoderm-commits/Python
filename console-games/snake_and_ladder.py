import random
# <><><><><><><><><><><><><><><><><><><><><><>                       
print("                                ***************************")
print("                                * Snakes and leaders game *")
print("                                ***************************\n")
cp1=cp2=0
print("************* Hint Box *")
print("|Sanke        Leader   |")
print("|24 -> 13     12 -> 21 |")
print("|10 -> 3      5 -> 15  |")
print("************************\n")
# <><><><><><><><><><><><><><><><><><><><><><>
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
n1=input("Player 1 : Type yor name : ")
n2=input("Player 2 : Type yor name : ")
n1=n1.title()
n2=n2.title()
print("")
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
while True:
  # *************************************
  if cp1>=25 :
    print(n1,"win the game")
    break
  elif cp2>=25:
    print(n2,"win the game")
    break
  elif cp1>=25 and cp2>=25: 
    print("You make a tie")
    break
  # ************************************
  # ====================================
  print("\n",n1,": Rolling the Dice...")
  p1=input("Press 'Enter' to Continue  ")
  p1=random.randint(1,6)
  cp1=cp1+p1
  if cp1==24:
    cp1=13
    print("Sorry ! you bitten by snake ")
  elif cp1==10:
    cp1=3
    print("Sorry ! you bitten by snake ")
  elif cp1==12:
    cp1=21
    print("Hurrah ! you got leader ")
  elif cp1==5:
    cp1=15
    print("Hurrah ! you got leader ")
  print("-"*15)
  # --------------------------------------
  print(n2,": Rolling the Dice ...")
  p1=input("Press 'Enter' to Continue  ")
  p2=random.randint(1,6)
  cp2=cp2+p2 
  if cp2==24:
    cp2=13
    print("Sorry ! you bitten by snake ")
  elif cp2==10:
    cp2=3
    print("Sorry ! you bitten by snake ")
  elif cp2==12:
    cp2=21
    print("Hurrah ! you got leader ")
  elif cp2==5:
    cp2=15
    print("Hurrah ! you got leader ")
  print("\n")
  # ========================================
  # ****************************************
  print("-"*30)
  print("\t|| Score Board || ")
  print(n1,"= ",cp1,"      ",n2," = ",cp2)
  print("-"*30)
  # ***************************************