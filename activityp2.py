import pandas as pd
movie_data=pd.read_csv("movie_data.csv")
#print(movie_data)
x=movie_data.iloc[:,:-1].values
print(x)
y=movie_data.iloc[:,-1].values
print(y)
hypothesis=None
for i in range(len(x)):
    if y[i]=="like":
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