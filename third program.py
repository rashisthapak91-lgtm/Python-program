student=["Rashi","Rohit","Delhi",77,98,]
print (student)
print (student[0])
print(student[1])
print(len(student))


list=['R','O','H','I','T','A','S','I']
print(list.sort())
print(list)
list.append("G")
print(list)
list.reverse()
print(list)
list.insert(0,"RASHI")
print(list)
list.remove("G")
print(list)
list.pop(8)
print(list)


movie=[]
movie1=input("enter first movie:")
movie2=input("enter second movie:")
movie3=input("enter third movie:")

movie.append(movie1)
movie.append(movie2)
movie.append(movie3)
 
print(movie)

print(movie.sort())
print(movie)
movie[2]="baarish"
print(movie)
movie.append("rashi")
print(movie)



list1=[7,8,7]
list2=[1,4,9]
copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
   print("palindrome")
else:
    print("not palindrome")
    
    
    
x1=["RACECAR"]
x2=["RACE"]
copy_x1=x1.copy()
copy_x1.reverse()

if(copy_x1==x1):
    print("palindrome")
else:
    print("not palindrome")
    
    

grade=('C','D','B','R','R','A','S','T','Y')
print(grade.count("R"))


grade=('A','A','R','C','T','H','J','U','O','P','A','E','A')
print(grade)
print("count the number with grade A=", grade)
