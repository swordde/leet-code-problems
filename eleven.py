def mergelist(list1,list2):

    

    for i in list2:

            list1.append(i)
    list1.sort()

    return list1

i = mergelist([],[0])

print(i)
