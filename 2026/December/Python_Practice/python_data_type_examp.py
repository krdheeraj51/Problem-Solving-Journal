# thee are 5 different data types in python 
# inpt
# float 
# string 
# tupple
# dictionary 
a = "A is a string "
b = "B is another string"
print(a+" Conact two var "+b)

# Define list here : Mutable Data type 

list =[4,5,"Dheeraj",8,7.5]
print(list[2])
print(list[-1])
print(list[1:4])
list.insert(3,"city")
print(list)
print(list[1:4])
list.append("Sunny")
print(list)
list[2]="DHEERAJ"
print("Final List",list)

# Tupple Data ::: Immutbale data type 

val= (1,2,"Dheeraj")
print("Tupple Examples :::")
print(val[1])
print(val[2])

# Dictionary Data Type 
print("Dictionary Examples ::::")
dict ={1:"a is a number","b":"b is second number","c":"Hello World"}
print(dict["c"])
print(dict[1])

dict1= {"fisrt_name":"Dheeeraj"}
print("dict1 :::",dict1)
dict1["last_name"]="Kumar"
print("dict1 :::",dict1)