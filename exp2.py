import pandas as pd 
df=pd.DataFrame({
    "rollno":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "dept":["IT","CSE","AIML","AIML","IT"],
    "marks":[60,35,43,56,78],
    "DOB":pd.to_datetime(["2002-12-06","2001-08-25","2002-03-03","2003-04-04","2004-05-05"])
    })
print(df)
print("\n")
#for print sample 5 records 
print(df.head(3))
print("\n")
#for print last 5 records
print(df.tail(3))
print("\n")
print(df['rollno'])
print("\n")
print(df[['rollno','name','dept']])
print("\n")
df["status"] = ["pass","fail","pass","fail","pass"]
print(df)
print("\n")
df["birthyear"] = df["DOB"].dt.year
print(df)
print("\n")
df["birthmonth"] = df["DOB"].dt.month
print(df)
print("\n")
df["birthdate"] = df["DOB"].dt.day
print(df)
#filter by row based on condition
f1=df[df["dept"]=="AIML"]
print(f1)
#filter the records based on marks>=45
f2=df[df["marks"]>=45]
print(f2)
#filter the records based on multiple conditions
f3=df[(df["dept"]=="AIML")&(df["marks"]>=45)]
print(f3)

