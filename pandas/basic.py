
import pandas as pd
#print("Pandas : ",pd)
print(pd.__version__)
print("Pandas library");

x=[1,2,4,5,7,4,8];
ser=pd.Series(x,dtype="float");
print(ser);
ser=pd.Series(x,index=['a','b','c','d','e','f','g'],name="pythonPandas");

print(ser);

print("Single element : ",ser["c"]);

print(type(ser));
dic={'pro':["python","c","js","java"],"por":[12,13,14,15],"rank":[1,3,4,2]};
dicSer=pd.Series(dic,name="Dictionary");
print(dicSer);
print(type(dicSer));

s1=pd.Series(12,index=[1,2,3,4,5,6]);
s2=pd.Series(12,index=[1,2,3,4],dtype="float");
print(s1)
print(s2)
print(s1+s2);