def sum():
    list=[]

    user=int(input("Enter how many numbers you want:"))

    for i in range(user):
        choice=int(input(f"Enter element{i}:"))
        list.append(choice)

    total=0
    for i in range(len(list)):
     total=total + list[i]
    return(f"total is {total}")    
s=sum()
print(s)