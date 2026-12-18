#remove duplicates
a={"apple","mango","orange","apple"}
print(a)

#count unique
a={"apple","mango","orange","apple"}
count=0
for i in a:
        count+=1
print(count)

#common elements in sets
a={"apple","mango","orange","apple"}
b={"carrot","apple","onion","mango"}
print(a&b)

#vowels present in string
a=set("apple")
#ch={'a','e','i','o','u'}
for i in a:
    if i in "aeiou":   
       print(i)

#check all character in string are unique
a=set("apple")
b="apple"
if len(a)==len(b):
    print("unique")
else:
    print("not unique")

#find the missing number in a set from 1 to n
a={1,2,5,6}
n=6
for i in range(1,n+1):
    if i not in a:
        print(i)

#find 1st unique elements in set
a = ["apple", "mango", "orange", "apple", "orange"]
uniq = set()
for i in a:
    if i in uniq:
        print(i)
        break
    uniq.add(i)

#pangram
a = "the quick brown fox jumps over the lazy dog"
b = set(a.lower())
ch = set("abcdefghijklmnopqrstuvwxyz")
if ch.issubset(b):
     print("Pangram")
else:
     print("not Pangram")

#--------methods---------
SetA = {10, 20, 30, 40}
SetB = {30, 40, 50, 60}
print("add:", SetA.add(70))
print("update:", SetA.update([80, 90]))
print("set A:", SetA)
print("length:", len(SetA))
print("remove:", SetA.remove(20))
print("discard:", SetA.discard(100))
b = SetA.copy()
print("pop",b.pop())
print("backup:", b)
print("union:", SetA | SetB)
print("intersection:", SetA & SetB)
print("difference:", SetA - SetB)
print("Symmetric difference:", SetA ^ SetB)
print("subset:", SetA.issubset(SetB))
print("superset:", SetA.issuperset(SetB))
print("disjoint:", SetA.isdisjoint(SetB))
SetA.clear()
print("Clear Set:", SetA)
print("Length:", len(SetA))
print("Backup:", b)
