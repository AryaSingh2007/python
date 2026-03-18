# Programed by:Arya Singh
# Roll no:22
# List assignment no:23
list=[45,60,10,80,55,90]
total_run=0
count=0
print("highest score",max(list))
for i in list:
    total_run+=i
    if i>50:
        count+=1
print("total runs",total_run)
print("run>50 number",count)
