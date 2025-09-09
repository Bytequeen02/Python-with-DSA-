def next_greatest_letter(letters, target):
    left,right = 0,len(letters)
    while left < right : 
        mid = left + (right - left)//2
        if leters[mid] > target:
            right = mid
        else:
            left = mid +1 
    return letters[left% len(letters)]
            
            
            