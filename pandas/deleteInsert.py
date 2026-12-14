import pandas as pd;
d={"X":[6,5,43,3,22],"Y":[32,34,4,5,6]};
arth=pd.DataFrame(d,index=['i','ii','iii','iv','v']);
print(arth);

arth.insert(2,"Dub",arth["X"]);
print(arth);

arth.insert(3,"C",[7,6,5,4,3]);
print(arth);

arth.insert(4,"Oth",arth["Dub"][2:4]);
print(arth);

s=arth.pop("C");
print(s);

print(arth);

del arth["X"];
print(arth);