def p1():
  for i in range(5):
    for j in range(1,6):
      print("* ",end="")
    print("")
p1()

print("")

def p2():
  for i in range(5):
    for j in range(1,6):
      print(j,"",end="")
    print("")
p2()

print("")

def p3():
  for i in range(1,5):
    for j in range(0,i):
      print(i,"",end="")
    print("")
p3()

print("")

def p4():
  for i in range(1,6):
    for j in range (1,6):
      if (i==1 or j==1) or (i==5 or j==5):
        print("* ",end="")
      else:
        print("  ",end="")
    print("")
p4()


def p5():
  i=0
  while i<6:
    j=1
    while j<i+1:
      print(j,"",end="")
      j=j+1
    print("")
    i=i+1
p5()

print("")

def p6():
  i=0
  while i>6:
    j=1
    while j>i-1:
      print(j,"",end="")
      j=j+1
    print("")
    i=i+1
p6()

print("")

def p7():
  for i in range(0,5):
    for k in range(i,4):
      print(" ",end="")
    for j in range(1, i + i + 2):
        print("*", end="")
    print("")
p7()

print("")

def p8():
  i=0
  while i<5:
    j=1
    while j<i+i+2:
      print(j,"",end="")
      j=j+1
    print("")
    i=i+1
p8()

print("")

def p9():
    l=["A","B","C","D","E","F","G","H","I","J","K"]
    k = 0
    for i in range(1, 6):
        for j in range(1, 6):
            if (i == 1 or j == 1) or (i == 5 or j == 5):
                print("*  ", end="")
            else:
                print(l[k],"", end=" ")
                k = k + 1
                if k == 3:
                    k = 4
                elif k == 7:
                    k = 8
                elif k == 11:
                    k = 12
        print()
p9()

print() 

def q10():

    for i in range(1, 5):
        for space in range(4 - i):
            print(" ", end="")
        for star in range(2 * i - 1):
            print("*", end="")
        print()
    for i in range(3, 0, -1):
        for space in range(4 - i):
            print(" ", end="")
        for star in range(2 * i - 1):
            print("*", end="")
        print()
q10()

print()

def q11():

    n = 5

    for i in range(1, n + 1):

        for j in range(1, i + 1):
            print("*", end="")

        for space in range(1, (2 * (n - i)) + 1):
            print(" ", end="")

        for j in range(1, i + 1):
            print("*", end="")

        print()

    for i in range(n - 1, 0, -1):

        for j in range(1, i + 1):
            print("*", end="")

        for space in range(1, (2 * (n - i)) + 1):
            print(" ", end="")

        for j in range(1, i + 1):
            print("*", end="")

        print()

q11()

print()

def p12():
  l=["A","B","C","D","E","F","G","H","I","J","K"]
  for i in range(5):
    for j in range(0,6):
      print(l[j],"",end="")
    print("")
p12()

print()

def p13():
  l=["A","B","C","D","E","F","G","H","I","J","K"]
  for i in range(1,5):
    for j in range(0,i):
      print(l[i],"",end="")
    print("")
p13()

print()

def q14():
  l=["A","B","C","D","E","F","G","H","I","J","K"]
  i=0
  while i<6:
    j=0
    while j<i+1:
      print(l[j],"",end="")
      j=j+1
    print("")
    i=i+1
q14()