
import pandas as pd
print(pd.__version__)

df=pd.read_csv("sv.txt",sep=",",header=None,names=["Ma","Ten","Lop","Quequan"])
# df=pd.read_csv("sv1.csv",sep=",",header=None,names=["Ma","Ten","Lop","Que quan"])
df1=pd.read_excel("SVEXCEL.xlsx",sheet_name="Sheet2",header=None,names=["Ma","Ten","Lop","Que quan"])
#nếu trong file excel có sẵn trường thì ko cần header và names
df2=df.sort_values(["Lop"])
df3=df.sort_values(["Ten"])
print(df)
print("\n")
print(df1)
print("\n")
print(df2)
print("\n")
print(df3)
print("\n")
#tìm data trong ds
df4=df.query('Quequan=="Ha Noi" or Lop=="A1"')
print(df4)
#c2
print("\n")
qq=["Thai Nguyen","Nam Dinh"]
df5=df.query('Quequan in @qq')
print(df5)


