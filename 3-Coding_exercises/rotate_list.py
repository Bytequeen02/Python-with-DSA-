def rotate_list(lst, k):
    if not lst:
        return []
    k = k % len(lst)
    for _ in range(k):
        last_element = lst.pop()
        lst.insert(0,last_element)
    return lst
    
lst = [1,2,3,4,5]
k = 2
print(rotate_list(lst,k))