#to detect maximum and minimum numbers from list
def value():
 list=[]
 user=int(input("Enter numbers you want:"))
 for i in range(user):
      add=int(input(f"Enter number {i}="))
      list.append(add)
 print(list)

 maximum = max(list)
 print("Maximum number in list is=",maximum)
 minimum = min(list)
 print("Minimum number in list is =",minimum)

value()   
 
    