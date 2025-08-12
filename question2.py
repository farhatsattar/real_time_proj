#detect common numbers from lists

def common():
    s1=[1,2,4,5,6,8]
    s2=[1,3,4,5,6,8,9]

    list1=set(s1)
    list2=set(s2)
    common_val=list1.intersection(list2)
    print(common_val)
common()    