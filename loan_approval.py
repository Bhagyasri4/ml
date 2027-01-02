import pandas as pd
loan_data = pd.read_csv("loan_data.csv")
#print(loan_data)
#split input and output
x=loan_data.iloc[:,:-1].values
print(x)
y=loan_data.iloc[:,-1].values
print(y)
#initialize hypothesis none
hypothesis=None
#perform loop for n rows
for i in range(len(x)):
    #take postive output values
    if y[i]=="Yes":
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