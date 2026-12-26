#create data frame for employee with following feilds:
#empno empname gender dept salary doj
#101   a        F      IT   25000 2000-12-08
# create 5 records
#1. filter employees of IT and female emp and salary>=20000
#2. filter the employees joioning year 2000
#3. with emp salary add+5000 for each emp and create new column as total_sal

import pandas as pd
df = pd.DataFrame({
    "empno":[101,102,103,104,105],
    "empname":["a","b","c","d","e"],
    "gender":["F","M","F","M","F"],
    "dept":["IT","CSE","AIML","IT","CSE"],
    "salary":[25000,30000,20000,19000,35000],
    "doj":pd.to_datetime(["2000-12-08", "1999-08-25", "2005-12-06", "2000-07-25", "1998-07-23"])
})

#1. filter employees of IT and female emp and salary>=20000
f1 = df[(df["dept"]=="IT") & (df["gender"]=="F") & (df["salary"]>=20000)]
print(f1)
print("\n")
#2. filter the employees joining year 2000
df["joiningyear"]=df["doj"].dt.year
f2 = df[df["joiningyear"]==2000]
print(f2)
print("\n")
#3. with emp salary add+5000 for each emp and create new column as total_sal
df["total_sal"]=df["salary"]+5000
print(df)