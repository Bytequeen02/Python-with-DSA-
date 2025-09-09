def remove_duplicates(lst):
    new_list = []
    for i in lst:
        #new_list.append(i)
        if (i in new_list):
            continue
        else:
            new_list.append(i)
    return new_list
    
lst = [1,2,2,3,4,4,5]
print(remove_duplicates(lst))