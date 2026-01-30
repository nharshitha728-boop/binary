arr=[1, 3, 5, 7, 9, 11]
x=11
left=0
right=len(arr)-1
while left<=right:
    mid=(left+right)
    if arr[mid]==x:
      n=mid
    if arr[mid]<x:
      left=mid+1
    else:
      right=mid-1
if n!=-1:
  print("Found at index",n)
else:
  print("Not found")
