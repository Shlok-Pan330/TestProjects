d1={"biscut":20,"chips":10,"coffee":20,"coke":40,"drink":40}
a= str(input("do you want something (type in yes or no):"))
l1=[]
while a=="yes":
    print(list(d1.keys())) 
    choose= str(input("what do you want:"))
    l1.append(choose)
    more=str(input("do you want to add anything(yes or no):"))
    if more=="no":
        a="no"
total=0        
for i in l1:
    total+=d1[i]
print("your total is:",total )