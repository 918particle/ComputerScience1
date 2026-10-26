values = [3,7,11,18,23,29,34,42,47,53,61,68,74,83,91]
def binary_search(values,target,low,high):
    if low>high:
        return -1
    mid = int((low+high)/2)
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values,target,low,mid-1)
    return binary_search(values,target,mid+1,high)

result = binary_search(values,74,-1,14)
print(result)
