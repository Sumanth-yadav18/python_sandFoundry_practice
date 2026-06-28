#23
#Python Program to Find Largest Number in a List 1
'''
import functools
l=eval(input('enter list : '))
print(functools.reduce(lambda a,b:a if a>b else b,l))
'''
#Python Program to Find Second Largest Number in a List 2
'''
l=eval(input('Enter list : '))
ans=sorted(l)
for ip in range(len(ans)): # 10,20,30,40,50 -->l-->5-2-->3
    if ip==len(ans)-2:
        print(ans[ip])
'''
#Python Program to Print Largest Even and Largest Odd Number in a List 3
'''
l=eval(input('Enter list : '))
odd_list=[]
even_list=[]
for ele in l:
    if ele%2==0:
        even_list.append(ele)
    else:
        odd_list.append(ele)
import functools as oper
print(f'laregest odd is {oper.reduce(lambda a,b:a if a>b else b,odd_list)}')
print(f'largest even is {oper.reduce(lambda a,b:a if a>b else b,even_list)}')
'''
#Python Program to Split Even and Odd Elements into Two Lists 4
'''
l=eval(input('Enter list : '))
odd_list=[]
even_list=[]
for ele in l:
    if ele%2==0:
        even_list.append(ele)
    else:
        odd_list.append(ele)
print('odd list is',odd_list)
print('even list is',even_list)
'''
#Python Program to Find Average of a List 5
'''
n=int(input('total ele in list : '))
l=[]
for i in range(n):
    l.append(int(input(f'Enter {i+1} ele : ')))
import functools as oper
summ=0
count=0
for ele in l:
    summ+=ele
    count+=1
print(f'average of list is {summ/count}')
'''
#Python Program to Print Sum of Negative Numbers, Positive Even & Odd Numbers in a List 6
'''
n=int(input('enter how many ele needs in list : '))
l=[]
for i in range(1,n+1):
    l.append(int(input(f'enter ele : ')))
nn=0
pEven=0
pOdd=0
for i in l:
    if i<0:
        nn+=i
    elif i%2==0:
        pEven+=i
    else:
        pOdd+=i
print('negative num',nn)
print('p e',pEven)
print('p odd',pOdd)
'''
#Python Program to Count Occurrences of Element in List 7
'''
n=int(input('enter limit of list : '))
l=[]
for i in range(1,n+1):
    l.append(int(input('Enter list ele : ')))
c=0
num=int(input('enter num : '))
for ele in l:
    if ele==num:
        c+=1
print(f'total {num} is there {c} time')
'''
#Python Program to Find the Sum of Elements in a List using Recursion 8
'''
def summ(n):#[5,7,3,5,10]
    if n==[]:
        return 0
    else:
        return n[0]+summ(n[1:])
print(summ(eval(input('Enter list : '))))
'''
#Python Program to Find the Length of a List using Recursion 9
'''
def listt(n):
    if n==[]:
        return 0
    else:
        return 1+listt(n[1:])
print(listt(eval(input('enter list : '))))
'''
#Python Program to Merge Two Lists and Sort it 10
'''
l1=eval(input('enter list : '))
l2=eval(input('enter list : '))
ans=sorted(l1+l2)
print(ans)
'''
#Python Program to Remove Duplicates from a List 11
'''
l1=eval(input('enter list : '))
l2=[]
for ele in l1:
    if ele not in l2:
        l2.append(ele)
print(l2)
'''
#Python Program to Swap the First and Last Element in a List 12
'''
l1=eval(input('enter list : '))
l2=[None]* len(l1) #creates new list same l1 with none
for i in range(len(l1)):
    if i==0:
        l2[-1]=l1[i]
    elif len(l1)-1==i:
        l2[0]=l1[i]
    else:
        l2[i]=l1[i]
else:
    print(l2)
'''
#Python Program to Sort a List According to the Second Element in Sublist 13
'''
l=eval(input('enter list : '))
print(sorted(l,key=lambda n:n[1]))
'''
#Python Program to Return the Length of the Longest Word from the List of Words 14
'''
l=ast.literal_eval(input('enter list : '))
print(max(l,key=len))
import functools
print(functools.reduce(lambda x,y: x if len(x)>len(y) else y,l))
'''
#Python Program to Find the Number Occurring Odd Number of Times in a List 15 ✖️
'''
l=eval(input('enter list : '))
result=0
for ele in l:
    result^=ele
print(result)
'''
#Python Program to Generate Random Numbers from 1 to 20 and Append Them to the List 16 ✖️
'''
import random
n=int(input('limit of list : '))
l=[]
for i in range(1,n+1):
    l.append(random.randint(1,20))
print(l)
'''
#Python Program to Remove the ith Occurrence of the Given Word in a List 17
'''
n=int(input('list limit : '))
l=[]
for i in range(n):
    l.append(input('enter ele : '))
print(l)
word=input('enter word which should remove : ')
n1=int(input('enter which accurance should remove'))
result=False
count=0
for ele in range(len(l)):
    if l[ele]==word:
        count+=1
        if count==n1:
            del l[ele]
            result=True
            break
if not result:
    print('ith accurance of words not there in list')
else:
    print('after modification',l)
'''
