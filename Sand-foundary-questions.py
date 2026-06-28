#WAP TO FIND GIVEN NUMBER IS EVEN OR ODD 1
'''
n= int(input('NUM : '))
if n%2!=0:
    print(f'{n} is odd')
else:
    print(f'{n} is even')
'''

#WAP RO FIND POSTIVE ON NEGATIVE NUM ? 2
'''
n=int(input('NUM : '))
if n>=0:
    print(f'{n} is positive num')
else:
    print(f'{n} is negative num')
'''

#WAP TO PRINT ODD NUMS IN GIVEN RANGE? 3
'''
n=int(input())
for num in range(1,n+1,2):
    print(num)
'''

#WAP TO CHECK GIVEN NUM IS PALINDROME OR NOT ? 4
'''
n=int(input())
dummy=n
res=0
while dummy>0:
    rem=dummy%10
    res=res*10+rem
    dummy=dummy//10
print(res)
if res==n:
    print('palindrome')
else:
    print('not palindrome')
'''

#WAP TO REVERSE A NUMBER 5
'''
n=int(input('NUM :'))
dummy=n
res=0
while dummy>0:
    rem=dummy%10
    dummy=dummy//10
    res=res*10+rem
print(res)
'''

#WAP TO PRINT INTEGERS THAT AREN'T DIVSIBLE WITH 2 OR 3 [6]
'''
n=int(input())
for num in range(1,n+1):
    if num%2!=0 and num%3!=0:
       print(num) 
'''

#WAP TO PRINT NUM WHICH IS DIVISIBLY WITH 7 AND MULTIPLE OF 4 [7]
'''
s1=7 must divisible with 7 iwhen it become zero that number must divsible with5 and rem should become 0

n=int(input())
for num in range(1,n+1):
    if num%7==0 and num%5==0:
        print(num)
'''
#WAP TO PRINT NUM WHICH aren't DIVISIBLY WITH 3 AND 2 [8]
'''
n=int(input())
for num in range(1,n+1):
    if (num%2!=0 and num%3!=0):
        print(num)
'''
#WAP TO PRINT NUM which is is divsible with given num 9
'''
n=int(input())
for num in range(1,n+1):
    if num%n==0:
        print(num)

lower=int(input("Enter lower range limit:"))
upper=int(input("Enter upper range limit:"))
n=int(input("Enter the number to be divided by:"))
for i in range(lower,upper+1):
    if(i%n==0):
        print(i)
'''
#Python Program to Find Sum of Digits of a Number 10
'''
n=int(input())
ans=0
dummy=n
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans+=rem
print(ans)
'''
#Python Program to Find Sum of Digit of a Number using Recursion 11
'''
def summ(n):
    if n==0:
        return 0
    else:
        return n%10+summ(n//10)
print(summ(int(input())))
'''
#Python Program to Find Sum of Digit of a Number Without Recursion 12
'''
n=int(input())
l=[]
dummy=n
while dummy>0:
    rem=dummy%10
    dummy//=10
    l.append(rem)
print(sum(l))
'''
#Python Program to Count the Number of Digits in a Number 13
'''
n=int(input())
dummy=n
ans=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans+=1
print('total digits is',ans)
'''
#Python Program to Find All the Divisors of an Integer 14
'''
l=[]
n=int(input())
for num in range(2,n+1):
    if n%num==0:
        l.append(num)
print(min(l))
'''
#Python Program to Print Table of a Given Number 15
'''
n=int(input())
for i in range(1,11):
    print(f'{n} * {i} = {n*i}')
'''
#Python Program to Print Binary Equivalent of an Integer using Recursion 16
'''
l=[]
def binary(n):
    if n==0:
        return  
    rem=n%2
    l.append(rem)
    binary(n//2)
binary(20)
for i in reversed(l):
    print(i,end=' ')

l=[]
def binary(n):
    if n==0:
        for i in reversed(l):
            print(i,end=' ')
        return  
    rem=n%2
    l.append(rem)
    binary(n//2)
binary(20)
'''
#Python Program to Print Binary Equivalent of an Integer using without Recursion 17
'''
n=int(input())
l=[]
dummy=n
while dummy>0:
    rem=dummy%2
    dummy//=2
    l.append(rem)
for i in reversed(l):
    print(i,end='')
'''
#Python Program to Calculate Grade of a Student 18
'''
n1=int(input('1'))
n2=int(input('2'))
n3=int(input('3'))
n4=int(input('4'))
n5=int(input('5'))
avg=((n1+n2+n3+n4+n5)/5)
if avg >=90:
    print('A grade',avg)
elif avg>=75 and avg<90:
    print('B grade',avg)
elif avg>=50 and avg<75:
    print('C grade',avg)
elif avg>=35 and avg<50:
    print('D grade',avg)
else:
    print('Fail',avg)
'''
#Python Program to Check Whether a given Year is a Leap Year 19
'''
n=int(input('Year : '))
if (n%4==0 and n%100!=0) or (n%100==0 and n%400==0):
    print('Leap year',n)
else:
    print('Normal year',n)
'''
#PYTHON PROGRAM TO VALIDATE THE GIVEN DATE 20
'''
n=input()
dd,mm,yy=n.split('/')
dd=int(dd)
mm=int(mm)
yy=int(yy)
if dd>=1 and mm<=31:
    if mm>=1 and mm<=12:
        if(yy%4==0 and yy%100!=0) or (yy%400==0 and yy%100==0):
            ans='leap'
        else:
            ans='normal'
        if mm in(1,3,5,7,9,10,12) and dd<=31:
            print('Valid normal year')
        elif mm in (4,6,8,11) and dd<=30:
            print('valid normal year')
        elif mm==2 and dd<=29 and ans=='leap':
            print('valid leap year')
        elif mm==2 and dd<=28 and ans=='normal':
            print('valid leap year')
        else:
            print('invalid')
    else:
        print('invalid month')
else:
    print('invalid date')
'''
#Python Program to Convert Centimeters to Feet and Inches 21
'''
cm=int(input('enter height : '))
i=0.394*cm
f=0.328*cm
print('feet is',round(i,2))
print('inches is',round(f,2))
'''
#Python Program to Read a Number n and Compute n+nn+nnn
'''
n=int(input('enter n : '))
s=str(n)
s1=s+s
s2=s+s+s
con=n+int(s1)+int(s2)
print(con)
'''















