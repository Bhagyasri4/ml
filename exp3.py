#create dataframe for employees with following fields empno, empname, gender, dept, salary, DOJ
#filter employees of IT and female emp and salary>=20000
#filter the employees joining year is 2000
#with emp salary add +5000 for each emp and create new column as tot_sal 

import pandas as pd
df=pd.DataFrame({
    "empno":[101,102,103,104,105],
    "empname":["a","b","c","d","e"],
    "gender":["M","F","M","F","M"],
    "dept":["IT","IT","AIML","CSE","IT"],
    "salary":[20000,25000,30000,15000,40000],
    "DOJ":pd.to_datetime(["2000-12-06","1999-08-25","2000-03-03","2001-04-04","2002-05-05"])
})
print(df)
print("\n")
#filter employees of IT and female emp and salary>=20000
f1=df[(df["dept"]=="IT") & (df["gender"]=="F") & (df["salary"]>=20000)]
print(f1)
#filter the employees joining year is 2000
f2=df[df["DOJ"].dt.year==2000]
print(f2) 
#with emp salary add +5000 for each emp and create new column as tot_sal
df["tot_sal"]=df["salary"]+5000
print(df)