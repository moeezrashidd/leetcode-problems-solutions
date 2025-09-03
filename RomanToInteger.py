s="MCMXCIVIX"
s= s.replace("IV" , "IIII").replace("IX" , "VIIII")
s= s.replace("XL","XXXX").replace("XC" , "LXXXX")
s= s.replace("CD","CCCC").replace("CM" , "DCCCC")
print(s)
res=0
for i in s :
 if i=="I":
  res+=1
 elif i =="V":
  res+= 5  
 elif i =="X":
  res+= 10 
 elif i =="L":
  res+= 50  
 elif i =="C":
  res+= 100 
 elif i =="D":
  res+= 500
 elif i =="M":
  res+= 1000  
 else:
  print("!!Given Sting is wrong!!") 

print(res)  