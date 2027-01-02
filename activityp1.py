import pandas as pd
student_data=pd.read_csv("student_data.csv")
#print(student_data)
x=student_data.iloc[:,:-1].values
print(x)
y=student_data.iloc[:,-1].values
print(y)
hypothesis=None
for i in range(len(x)):
    if y[i]=="pass":
        if hypothesis is None:
            hypothesis=x[i].copy()
        else:
            for j in range(len(hypothesis)):
                if hypothesis[j]!=x[i][j]:
                    hypothesis[j]="?"
        print("record ",i+1);
        print("hypothesis: ",hypothesis)
        print("______________________________")
print("final hypothesis: ",hypothesis)