"""
To find the largest in array

"""
def findLargest(array: list[int]) -> int:
    if not array:
        return None  # Handle empty array
    
    largest = array[0]
    for num in array[1:]:
        if num > largest:
            largest = num
    return largest