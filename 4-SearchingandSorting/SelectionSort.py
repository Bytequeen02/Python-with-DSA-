def selection_sort(lst):
    n = len(lst)

    for i in range(n-1):
        small = i
        for j in range(i+1,n):
            #small = min(lst[n-1])
            if ( lst[j] < lst[small]):
                small = j
        lst[i], lst[small] = lst[small],lst[i]
    return (lst)

unsorted_lst = [12,11,32,25,90,22]
sorted_list = selection_sort(unsorted_lst)
print("sorted list is : ",sorted_list)