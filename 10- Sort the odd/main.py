def sort_array(source_array):
    jaigah=[]
    maghdar=[]
    for key,value in enumerate(source_array):
        if value%2==1:
            maghdar.append(value)
            jaigah.append(key)
    maghdar.sort()

    for i in range(len(jaigah)):
        source_array[jaigah[i]]=maghdar[i]
    
    return source_array

print(sort_array([1, 111, 11, 11, 2, 1, 5, 0]))



# def sort_array(arr):
#   odds = sorted((x for x in arr if x%2 != 0), reverse=True)
#   return [x if x%2==0 else odds.pop() for x in arr]