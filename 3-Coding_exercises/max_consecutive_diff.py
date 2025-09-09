def max_consecutive_difference(lst):
    max_diff = 0
    for i in range(1,len(lst)):
        current_diff = abs(lst[i]- lst[i-1])
        if (current_diff > max_diff):
            max_diff = current_diff
    return max_diff
    
lst = [1,7,3,10,5]
print(max_consecutive_difference(lst))
            
