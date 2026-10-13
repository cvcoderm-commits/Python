print("...........................")
print(":     Mahir Pay           :")
print("...........................")
print("")
# 
n1=input("User 1 Type your name : ")
print("")
n2=input("User 2 Type your name : ")
print("")
print(n1)
bp=input("Type your bank password : ")
bb1=eval(input("bank balance = "))
# 
print("")
print("***************************")
print("")
print(n2)
bp1=input("Type your bank password : ")
if bp1==bp:
  print("password is takken")
  bp1=input("Type another password : ")
bb2=eval(input("bank balance = "))

# deposite 
# usser 1
print("") 
print("***************************")
print("")
print(n1, " :- You want to deposite money to ",n2 ,)
d1=input("[Yes/No] ? : ")
if (d1=="Yes") or (d1=="yes"):
  dm=eval(input("How many you want to diposite ? ₹ "))
  dp=input("enter your bank password : ")
  if dp==bp:
    sb=bb1
    sb=bb1-dm
    bb2=bb2+dm
    print("payment Successful ! ")
    print("")
print("")

ssb=input("You want to see your bank balance [Yes/No] ? ")
if (ssb=="Yes") or (ssb=="yes"):
  ssbp=input("type you bank password to see bank balace : ")
  if ssbp==bp:
    print("bank balance = ",sb)
    
print()
print("***************************")
print("")

# user 2
print(n2," :- You want to deposite money to", n1)
d2=input("[Yes/No] ? ")
if (d2=="Yes") or (d2=="yes"):
  dm1=eval(input("How many you want to diposite ? ₹ "))
  dp1=input("enter your bank password : ")
  if dp1==bp1:
    sb1=bb2
    sb1=bb2-dm1
    bb2=bb2+dm1
    print("payment Successful ! ")
    print("")
print("")
ssb1=input("You want to see your bank balance [Yes/No] ? ")
if (ssb1=="Yes") or (ssb1=="yes"):
  ssbp1=input("type you bank password to see bank balace : ")
  if ssbp1==bp1:
    print("")
    print("bank balance = ",bb2)

