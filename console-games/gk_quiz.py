# G.K quize
# welcome to G.K Quize
print("")
print("************************")
print("| Welcome to G.K quize |")
print("************************")
score=0
print("")

#Question 1
q1=input("1. which is the capital of india?  ")#delhi
ans1="delhi"
if (q1==ans1) or (q1=="Delhi"):
  score=score+1 

print("")

#Question 2
q2=input("2. What is financial capital of India?  ")#mumbai
ans2="mumbai"
if (q2==ans2) or (q2=="Mumbai"):
  score=score+1

print("")

#Question 3
q3=input("3. which is the largest animal in the world?  ")#blue whale
ans3="blue whale"
if (q3==ans3) or (q3=="Blue Wlahe") or (q3=="Blue whale") or (q3=="blue Whale") or (q3=="Blue-Wlahe") (q3=="Blue-wlahe") or (q3=="blue-Wlahe"): 
  score=score+1

print("")

#Question 4
q4=input("4. What is the national flower of India?  ")#Lotus
ans4="lotus"
if q4==ans4:
  score=score+1

print("")

#Question 5
q5=input("5. What is the national language of India?  ")#Hindi
ans5="hindi"
if q5==ans5:
  score=score+1

print("")

#Question 6
q6=input("6. What is the national sports of India?  ")#Hockey
ans6="hockey"
if q6==ans6:
  score=score+1

print("")

#Question 7
q7=input("7. seven is the jursy number of which player?  ") #dhoniiii
ans7="M.S dhoni"
if q7==ans7:
  score=score+1

print("")

#question 8
q8=input("8. Which is richest state in India?  ")# Maharashtra
ans8="maharashtra"
if q8==ans8:
  score=score+1 

print("")

q9=input("9. which year we had won first world cup?  ")# 1983
ans9="1983"
if q9==ans9:
  score=score+1

print("")

q10=input("10. which is th india's largest state?  ")# uttar pradesh
ans10="up"
if q10==ans10:
  score=score+1 

print("")
print("you score ",score,)
print("")

if score>9:
  grade="A"
elif score>6:
  grade="B"
elif score>2:
  grade="C"
else:
  grade="F"

# for print grade
if grade=="F":
  print("Your G.K is very weak")
elif score>9:
  print("▶ ▷ ≫ ⫸ ≽ You are the topper master ≼ ⫷ ≪ ◁ ◀ ")
else:
  print("Your grade is ≽", grade ,"≼")
  print("")

print("***********************************")
print("| Thank you for playing G.K Quize |")
print("***********************************")
print("")