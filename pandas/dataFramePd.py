import pandas as pd;

l=[1,2,3,4,5];
df=pd.DataFrame(l);
df1=pd.DataFrame(l,index=['a','d','s','f','g']);
df2=pd.DataFrame(l,index=['i','ii','iii','iv','v'],dtype="float");
print(df);
print(df1);
print(df2);

dfl=pd.DataFrame([[1,2,3,4,5],[6,7,8,9,10],[5,4,3,2,1]]);
print(dfl)
print(type(dfl));
y=[[1,2,3,4,5],[6,7,8,9,10],[5,4,3,2,1]];
dfl1=pd.DataFrame(y,index=['a','s','d']);
print(dfl1)
print("single : ",dfl1[2]["a"])
print(type(dfl1));

dc={'A':[1,2,3,4,5],'S':['a','b','s','f','j'],1:[2,3,5,7,5]}
dfdc=pd.DataFrame(dc,columns=["A","S",1],index=['i','ii','iii','iv','v']);
print(dfdc);
print(type(dfdc));
s=pd.DataFrame(dfdc);
print("duble : \n",s,"\n hello \n")

dc={"X":pd.Series([1,2,3,4,5],index=['i','ii','iii','iv','v']),"Y":pd.Series(['a','b','s','f','j'],index=['i','ii','iii','iv','v'])};

dfs=pd.DataFrame(dc);
print(dfs)
print(dfs["X"])
print(dfs["Y"])
print(type(dfs));
dfs1=pd.DataFrame(dc);
print(dfs1['X']["iii"])
print(type(dfs1));

