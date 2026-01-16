name = input ("enter your name:")
print ("length of your name is",len(name))


name = ("Rashi Sthapak")
print ("length of name is ",len(name))

str="hello my self @ rashi @ i m happy to see you @"
print(str.count("@"))


num=int(input("enter number:"))
rem=num%2
if(rem==0):
 print("EVEN")
else:
    print("ODD")
    
    
a=int(input("enter first number:"))  
b=int(input("enter second number:")) 
c=int(input("enter third number:"))   
if (a>=b and a>=c):
    print("first number is largest", a)
    
elif(b>c):
    print("second number is largest", b)

else:
    print("third number is largest", c) 
    
    
x=int(input("enter number:"))
if(x%7==0):
  print("muliple of 7")
else:
  print("not a multiple") 
  
  
marks=80
if(marks>=90):
    grade="A"
elif(marks>=80 and marks<90):
     grade="B"
elif(marks>=70 and marks<80):
    grade="C"
 
else:
    grade="D"
print("grade of student",grade)
print(marks)










