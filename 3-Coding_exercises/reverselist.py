def reverse_list(lst):
    begin = 0
    end= len(lst)-1
    while begin<end:
        lst[begin],lst[end]= lst[end],lst[begin]
        start += 1
        end -= 1
    return lst
lst=[1,2,3,4,5]
print(reverse_list)
