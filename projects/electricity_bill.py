Customers=[]
fc=250
fca=80
ed=100

while True:
  print("press1.Add customer \npress2.Show details\npress3.bill genret for 1 coustmer\npress 4.Exit")
  ch=int(input(""))
  if ch==1:
    name=input("Enter customer Name : ")
    sdate=input("Enter Start Date : ")
    edate=input("Enter End Date : ")
    ddate=input("Enter Due Date : " )
    pr=eval(input("Enter Previus Reading : "))
    cr=eval(input("Enter Current Reading : "))
    unit_consuemed=cr-pr
    if unit_consuemed<=100:
      charge=unit_consuemed*5
    elif unit_consuemed>=101 and unit_consuemed<=300:
      charge=unit_consuemed*7
    elif unit_consuemed>=301 and unit_consuemed<=500:
      charge=unit_consuemed*9
    else:
      charge=unit_consuemed*12
      
    sub_total=charge+(fc+fca+ed)
    tax=sub_total*0.10
    gtotal=sub_total+tax
    
    
    details={}
    details["Id"]=len(Customers)
    details["name"]=name
    details["Start_date"]=sdate
    details["End_date"]=edate
    details["Due_date"]=ddate
    details["previous_reading"]=pr
    details["current_reading"]=cr
    details["Unit_consuemed"]=unit_consuemed
    details["charge"]=charge
    details["Final_total"]=gtotal
    
    Customers.append(details)
  elif ch==2:
  
    print("ID NAME SDATE EDATE DUEDATE PREV_READ  CURRENT_READ UNIT_CONSUMED CHARGE  TOTAL");
    for i in Customers:
      for j in i:
        print(i[j],end="   ") 
      
      print("\n")
  elif ch==3:
    idc=int(input("enter coustermer id : "))
    data=Customers[idc]
    print("\n")
    print("......................ELECTRICITY BILL.......................\n")
    for i in data:
      print(i," : ",data[i])

    print("Fixed Charge : ₹",fc)
    print("Fuel Cost Adjustment : ₹",fca)
    print("Electricity Duty : ₹",ed)
    print("-"*50)
    sub_total=int(data["charge"])+(fc+fca+ed)
    tax=sub_total*0.10
    gtotal=sub_total+tax
    print("Subtotal : ₹",sub_total)
    print("Tax (10%) : ₹",tax)
    print("-"*50)
    print("Grand Total : ₹",gtotal)
    print("Due Date",ddate)
  elif ch==4:
    break
  else:
    print("invalid choice")
  print("\n...........................................................\n")
  # printing the bill
  print("\n")
  print("ELECTRICITY BILL\n")
  print(name.title())
  print(id)
  print("Billing Period : ",sdate," to ",edate)
  print("-"*50)
  print("Previous Reading : ",pr)
  print("Current Reading : ",cr)
  print("Unit Consuemed : ",unit_consuemed)
  print("-"*50)
  print("Energy charge : ₹",charge)
  print("Fixed Charge : ₹",fc)
  print("Fuel Cost Adjustment : ₹",fca)
  print("Electricity Duty : ₹",ed)
  print("-"*50)
  print("Subtotal : ₹",sub_total)
  print("Tax (10%) : ₹",tax)
  print("-"*50)
  print("Grand Total : ₹",gtotal)
  print("Due Date",ddate)
