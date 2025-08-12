
#concatenation of strings
# first_name = "John Doe"
# last_name = "Smith"
# full_name ="fari" +" " +"khan"
# print(first_name + " "+ last_name )
# print(full_name)

# print(first_name[1])
# print(len(first_name))

# #list of strings
# fruits = ["apple", "banana", "cherry"]
# print(fruits[0])
# fruits.append("orange")
# print(fruits)
# fruits.remove("banana")
# print(fruits)

# print(len(fruits))

# #tuples(in tuples we cant change the values:cannot append or remove)
# fruits_tuple = ("apple", "banana", "cherry","kiwi")
# print(fruits_tuple[1])
# print(len(fruits_tuple))


# #dictionaries
# hotel_menu:dict = {}

# #add items to the hotel menu

# hotel_menu["pizza"] = 440
# hotel_menu["burger"] = 300
# hotel_menu["pasta"] = 350

# print(hotel_menu)

# #remove an item from the hotel menu
# del hotel_menu["burger"]
# print(hotel_menu)

# #how to access the value of a key in a dictionary
# price= hotel_menu["pizza"]
# print(price)

# #how to update the value of a key in a dictionary
# hotel_menu["pasta"] = 400
# print(hotel_menu)

# #how to clear a dictionary
# hotel_menu.clear()
# print(hotel_menu)

# vehicles:dict = {"car":"white",
#                  "bike":"black",
#                  "bus":"yellow",
#                  "truck":"blue",
#                  "auto":"blue"
#                  }

# #display the vehicles dictionary
# print(vehicles)

# color =vehicles["bike"]="red" #updating the value of a key
# print(vehicles)

# del vehicles["auto"]#removing a key-value pair

# print(vehicles)

# #input
# #take input from the user
# user_input = input("Enter your name: ")
# print(f"Hello, {user_input}!")

# number = int(input("Enter a number: "))
# print(int(number)+ 10)


#while loop
# number = (int(input("Enter a number: ")))


# x = 1
# while x <= 10:
#     print(f"{number}*{x}={number*x}")
#     x=x+1




# # #for loop
# for i in range(1,11,+2):
#    print(i)
   

# list=["apple", "banana", "cherry", "kiwi", "orange"]

# list.append("mango")#add an item to the list
# print(list)

# list[0]="grape"#update the first item
# print(list)
# del list[1]#remove the second item
# print(list)

# list.insert(1, "banana")#insert an item at the second position
# print(list)

# list.reverse()#reverse the list
# print(list)
name="ali"
isinstance(name,str)
print(isinstance(name,str))
print(type(name))

fraction = 1.8
print(isinstance(fraction, float))
print(type(fraction))
print(int(fraction))  # Convert float to int

class car:
    def __init__(self,color,model):
        self.color=color
        self.model=model
    def __str__(self):
      return f"A {self.color}, {self.model} car"

car1=car("red" ,"toyota") 
print(car1.color) 
print(car1) 

name = "John"
print(name.upper())  # Convert to uppercase
print(name.lower())

    