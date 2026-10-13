import random
print("")
us=0
l=["stone","paper","scissor"]
gc=random.choice(l)
print("                              Tic Tac Toe")
print("                Let's do Tournament Between me and you !")
print("                        (There will 3 round)")
for i in range(1,4):
  print()
  u=input("make a choice between (stone/paper/scissor) ")
  print("Computer choice ",gc)
  print("")
  if u=="stone" and gc=="scissor":
    us=us+1
    print("User Wins")
  elif u=="paper" and gc=="stone":
    us=us+1
    print("User Wins")
  elif u=="scissor" and gc=="paper":
    us=us+1
    print("User Wins")
  elif u==gc:
    print("you make a tie\n")
    u=input("make a choice between (stone/paper/scissor) ")
    print("Computer choice ",gc)
    if u=="stone" and gc=="scissor":
      us=us+1
      print("User Wins")
    elif u=="paper" and gc=="stone":
      us=us+1
      print("User Wins")
    elif u=="scissor" and gc=="paper":
      us=us+1
      print("User Wins")
    else:
      print("Coputer Wins")
  else:
    print("Coputer Wins")
if (us==2) or (us==3):
  print("Master ! You Win Tourment ")
else:
  print("Better Luck Next Time ")