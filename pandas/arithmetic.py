import pandas as pd;
d={"X":[6,5,43,3,22],"Y":[32,34,4,5,6]};
arth=pd.DataFrame(d,index=['i','ii','iii','iv','v']);
print(arth);

print("Addition of number ");
arth["Add"]=arth["X"]+arth["Y"];
print(arth);


print("Substraction of number ");
arth["Sub"]=arth["X"]-arth["Y"];
print(arth);


print("Multiplication of number ");
arth["Mul"]=arth["X"]*arth["Y"];
print(arth);


print("Division of number ");
arth["Div"]=arth["X"]/arth["Y"];
print(arth);


print("Module of number ");
arth["Rem"]=arth["X"]%arth["Y"];
print(arth);



arth["Get X"]=arth["X"]>3;
print(arth);

arth["Les Y"]=arth["Y"]<=5;
print(arth);