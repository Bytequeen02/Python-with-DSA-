def insertion_sort(lst):
    n = len(lst)
    for i in range(1,n):
        current = lst[i]
        correctPosition = i-1

        while correctPosition >=0:
            if (lst[correctPosition] < current):
                break
            else:
                lst[correctPosition +1]= lst[correctPosition]
                correctPosition-= 1
            lst[correctPosition+1] = current
    return (lst)


unsorted_lst = [12,11,32,25,90,22]
sorted_list = insertion_sort(unsorted_lst)
print("sorted list is : ",sorted_list)