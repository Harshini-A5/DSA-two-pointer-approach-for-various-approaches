#code to implement two pointer approach to reverse an array data type
'''inp:11,22,33,44,55,66 
   otp:66,55,44,33,22,11
   
   while l<r:
    a[l],a[r]=a[r]a[l]
l   +=1
    r-=1
l=0,r=5
0<5:->T
11<->66
l=1,r=4
1<4:->T
22<->55
l=2,r=3
2<3:->T
33<->44
l=3,r=2
3<2:->F'''

#code to swap two elements using two pointer approach
''' arr=list(map(int,input(" enter elements:").split()))
left=0
right=len(arr)-1
while left<right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print("reversed array:",arr)''' 

#code to check a palindrome with two pointer approach
''' s=input("enter string:")
l=0
r=len(s)-1
is_palindrome=True
while l<r:
    if s[l]!=s[r]:
        is_palindrome=False
    l+=1
    r-=1
if is_palindrome:
    print(s," is a palindrome")
else:
    print(s,"is not a palindrome")'''

#code to perform target sum and return the indics using two pointer approach
'''def val(arr,target):
    l=0
    r=len(arr)-1
    s=0
    while l<r:
        s=arr[l]+arr[r]
        if s==target:
            return (l,r)
        elif s<target:
            l+=1
        else:
            r-=1
    return -1
arr=list(map(int,input("elements:").split()))
target=int(input("enter target:"))
print(val(arr,target))'''

#code to remove duplicates in an array using two pointer approach
arr=list(map(int,input(" enter elements:").split()))
l=0
r=len(arr)-1
for i in range(len(arr)):
    if arr[i]==0:
        print("empty")
else:
    i=0
    for j in range(1,len(arr)-1):
        if arr[i]!=arr[j]:
            i+=1
            arr[i]=arr[j]
    print(arr[:i+1])