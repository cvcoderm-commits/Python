while True:
  import random
  print("press 1 to continue\npress 2 to exit")
  press=int(input(""))
  if press==1:
    l=["Heads","Tails"]
    cc=random.choice(l)
    yc=int(input("Type your choice [Heads = 0 , Tails = 1 ]: "))
    if (cc=="Heads") and (yc==0):
      print("Hurrah! you win the toss !")
    elif (cc=="Tails") and (yc==1):
      print("Hurrah!  win the toss !")
    else:
      print("You lose")
    print("Toss = ",cc)
  else:
    print("Thanks for playing")
    print("byeeeeee")
    break
