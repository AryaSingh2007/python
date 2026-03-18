# Programed by:Arya Singh
# Roll no:22
# List assignment no:21
marks=[78,65,89,90,56]
sum=0
avg=0
print(marks)
print(len(marks))
print("highest marks",max(marks))
print("lowest marks",min(marks))
for i in marks:
  sum+=i
  avg=sum//len(marks)
print("average marks",avg)

