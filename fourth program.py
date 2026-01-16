Dictionary={
    "movies":"yaariya"
    }
print(Dictionary["movies"])


info={
    "Name":"Rashi",
    "Age":"23",
    "Gender":"Female",
    "subjects":{
        "C":90,
        "C++":97,
        "JAVA":88,  
            },
    "percentage":90 ,  
}
print(info)
info["surname"]="Sthapak",
print(info)
print(len(info))
print(type(info))
print(info.keys())
print(info.values())
print(info.items())
print(info.get("Name"))
info2={
    "college":"DAVV",
    "city":"indore",
}
print(info2)
info.update(info2)
print(info)




collection={1,2,2,7,8,8,"rashi","rohit","rashi","hello","world","world"}
print(collection)
print(len(collection))
(print(type(collection)))
collection.add("love")
print(collection)
collection.remove(8)
print(collection)
collection.pop()
print(collection)
collection.clear()
print(collection)


set1={1,2,1,4,5}
set2={9,5,4,1}
print(set1.union(set2))
print(set1.intersection(set2))


dict={
    "Rashi":" Recently learning python ",
    "Mussu baby":"Create a mess in python code"
}
print(dict)


marks={}
x1=int(input("enter maths:"))
marks.update({"maths":"x1"})
x2=int(input("enter science"))
marks.update({"science":"x2"})
x3=int(input("enter evs:"))
marks.update({"evs":"x3"})










