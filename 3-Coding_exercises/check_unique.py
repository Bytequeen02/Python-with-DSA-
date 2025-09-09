def check_unique(lst):
    set1 = set()
    for i in lst:
        if (i in set1):
            return False
        set1.add(i)
            
    return True

lst = [1,2,3,4,5]
check_unique(lst)