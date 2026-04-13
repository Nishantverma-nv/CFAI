fruits={"apple","orange","banana","mango"}
for x in fruits:
 print(x)
 print("banana" in fruits)
 print("orange"  not in fruits)
 fruits.add("guava")
 # fruits.remove("orange")
 print(fruits)
 set1={"a","b","c"}
 set2={1,2,3}
 myset=set1.union(set2)
 print(myset)
 set1.update(set2)
 print(set1)
