#program to find average of list elements
lst=[10,20,30,40,50]
total=sum(lst)
avg=total/len(lst)
print("Average is:",avg)


#program to split list into even and odd
lst=[1,2,3,4,5,6,7,8,9]
even=[]
odd=[]
for num in lst:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("even numbers:",even)
print("odd number:",odd)


#program to find missing number in alist
n=int(input("enter n:"))
lst=list(map(int,input("enter numbers separated by space:").split()))
expected_sum=n*(n+1)//2
actual_sum=sum(lst)
missing=expected_sum-actual_sum
print("missing number is:",missing)



#program to find duplicate elements in a list
lst=[4,2,4,3,2,5,1,3,4]
seen=set()
duplicates=set()
for num in lst:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print("duplicate elements:",list(duplicates))



#program to reverse a list without using reverse()
lst=[1,2,3,4,5]
rev=[]
for i in range(len(lst)-1,-1,-1):
    rev.append(lst[i])
print("reversed list:",rev)
      
