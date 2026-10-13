import random 
# print("Press Ctrl + C to stop")
print("\nYou have 20 question you have to score more than 7 or 37 %\n")
m=0
for i in range(81):
  p=random.randint(1,4)
  if p==1: 
    print("------------------")
    a1=random.randint(1,1000)
    a2=random.randint(1,10000)
    print(a1,"+",a2)
    cs1=int(input("= "))
    print(" ")
    s1=a1+a2
    if cs1==s1:
      print("True")
      m+=1
    else:
      print("False")
      print(s1,": Is the right answer")
  elif p==2:
    print("------------------")
    a1=random.randint(1,10000)
    a2=random.randint(1,1000 )
    print(a1,"-",a2)
    cs1=int(input("= "))
    print(" ")
    s1=a1-a2
    if cs1==s1:
      print("True")
      m+=1
    else:
      print("False")
      print(s1,": Is the right answer")
  elif p==3:
    print("------------------")
    a1=random.randint(1,1000)
    a2=random.randint(1,100)
    print(a1,"*",a2)
    cs1=int(input("= "))
    print(" ")
    s1=a1*a2
    if cs1==s1:
      print("True")
      m+=1
    else:
      print("False")
      print(s1,": Is the right answer")
  elif p==4:
    print("------------------")
    a1=random.randint(1,1000)
    a2=random.randint(1,100)
    print(a1,"/",a2)
    cs1=float(input("= "))
    print(" ")
    s1=a1/a2
    if cs1==s1:
      print("True")
      m+=1
    else:
      print("False")
      print(s1,": Is the right answer")
#==============================
per=(m*100)/20
if per<59:
  grade='F'
elif 60<=per<69:
  grade='D'
elif 70<=per<79:
  grade='C'
elif 80<=per<89:
  grade='B'
else:
  grade='A'
if per%10>=8 and grade!='A':
    grade=grade+"+"
print("\n")
print("*******************************")
print("* Your percentage = ",per,"   *")
print("* Your grade is = ",grade,"   *")
print("*******************************")