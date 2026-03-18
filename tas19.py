
list=[1,1,0,1,0,1,1] #1=present,0=apsent
present=list.count(1)
apsent=list.count(0)
s=sum(list)
per=(s/len(list))*100
print("total present student",present)
print("total apsent student",apsent)
print(per)

