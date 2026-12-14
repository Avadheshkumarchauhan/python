
import pandas as pd
#print("Pandas : ",pd)
print(pd.__version__)
print("Pandas library");

x=[1,2,4,5,7,4,8];
ser=pd.Series(x,dtype="float");
print(ser);
ser=pd.Series(x,index=['a','b','c','d','e','f','g'],name="pythonPandas");

print(ser);
print(type(ser));

print(pd.Series())