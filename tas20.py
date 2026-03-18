# Programed by:Arya Singh
# Roll no:22
# List assignment no:20
matche_runs=[45,60,10,80,55,90]
sum_runs=0
for i in range(len(matche_runs)):
    sum_runs+=matche_runs[i]
print("total runs ",sum_runs)
matche_runs.sort()
print("highest score ",matche_runs[-1])
