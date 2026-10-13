l=[]
while True :
  print("")
  print("Press 1 to add coustamer\nPress 2 to show detail\nPress 3 to show detail of one\nPress 4 to exit ")
  press=int(input(""))
  print("")
  if press==1:
    n=input("Name : ")
    rn=int(input("Room Number (1 to 10 premium) : "))
    nosd=int(input("How many days to stay : "))
    rt=input("A.C or non A.C : ")
    total=0
    p=0
    if 1<=rn<10:
      charge=nosd*2000
      p=0
    else:
      charge=nosd*1200
      p=1
    total=charge*0.05
    if (rt=="A.C")or(rt=="a.c")or(rt=="AC")or(rt=="ac")or(rt=="Ac")or(rt=="aC"):
      ac=200
      rt="A.C"
      total=total+ac
    else:
      ac=0
      rt="Normal"
    detail={}
    detail["Id"]=len(l)
    detail["Name"]=n
    detail["Room Number"]=rn
    detail["Days to stay"]=nosd
    detail["Room type"]=rt
    if ac==200:
      detail["A.C charge"]=ac
    if p==0:
      detail["Premium Room Charge"]=800
      detail["Total Charge"]=charge
    else:
      detail["Charge"]=charge
    l.append(detail)
  elif press==2:
    print("Id  Name  Room_Number  Day_stay  Room_type  Charge")
    for i in l:
      for j in i:
        print(i[j],end="")
      print("")
  elif press==3:
    idc=int(input("enter coustermer id : "))
    data=l[idc]
    print("\n")
    print("......................Mashira Reasort.......................\n")
    for i in data:
      print(i," : ",data[i])
  elif press==4:
    break
  else:
    print("| invalid choie |")