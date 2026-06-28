



























#31 STRING
#Python Program to Check if a String is a Pangram or Not 1
'''
s=input('enter str : ').upper()
for i in range(65,91):
    if chr(i) not in s:
        print('Not Pangram')
        break
else:
    print('Pangram')
'''
#Python Program to Remove Odd Indexed Characters in a string 2
'''
s=input()
ss=''    
for ip in range(len(s)):
    if ip%2==0:
        ss+=s[ip]
print(ss)

s=input()
ss=''
for i in range(0,len(s),2):
    ss+=s[i]
print(ss)
'''
#Python Program to Remove the nth Index Character from a Non-Empty String 3
'''
s=input('string : ')
ip=int(input('IP : '))
ans=''
for i in range(len(s)):
    if i!=ip:
        ans+=s[i]
print(ans)
'''
#Python Program to Replace All Occurrences of ‘a’ with $ in a String 4
'''
s=input('enter str : ')
ans=''
for i in range(len(s)):
    if s[i]=='a':
        ans+='@'
    else:
        ans+=s[i]
print(ans)
'''
#Python Program to Replace Every Blank Space with Hyphen in a String 5
'''
s=input('enter str')
ans=''
for i in range (len(s)):
    if s[i]==" ":
        ans+='!'
    else:
        ans+=s[i]
print(ans)
'''
#Python Program to Reverse a String using Recursion 6
'''
s=input('str : ')
ans=''
def recursion(s):
    if len(s)==0:
        return s
    else:
        return recursion(s[1::])+s[0]
print(recursion(s))
'''
#Python Program to Reverse a String Without using Recursion 7
'''
s=input()
ans=''
for i in range(len(s)-1,-1,-1):
    ans+=s[i]
print(ans)
'''
'''
s=input()
ans=''
for i in range(-1,-(len(s)+1),-1):
    ans+=s[i]
print(ans)
'''
#Python Program to Find the Length of a String without Library Function 8
'''
s=input('str : ')
c=0
for i in s:
    c+=1
print('len of string is',c)
'''
#Python Program to Count the Number of Words and Characters in a String 9
'''
s=input('enter str : ')
wc=1
cc=0
for i in s:
    if i==" ":
        wc+=1
    else:
        cc+=1
print('total word is',wc)
print('total character count is',cc)
'''
#Python Program to Determine How Many Times a Given Letter Occurs in a String Recursively 10
'''
s=input('enter string : ')
ss=input('enter char to check how many time present in abobe string : ')
c=0
for ele in s:
    if ss==ele:
        c+=1
print(f'total present {c} time')
'''
#Python Program to Count Number of Lowercase Characters in a String 11
'''
s=input()
c=0
for ele in s:
    if ele.islower():
        c+=1
print(c)
'''
#Python Program to Count the Number of Vowels in a String 12
'''
n=input()
c=0
for ele in n:
    if ele in "AEIOUaeiou":
        c+=1
print(c)
'''
#Python Program to Count Number of Uppercase and Lowercase Letters in a String 13
'''
s=input('String : ')
uc=0
lc=0
for ele in s:
    if ele.islower():
        lc+=1
    elif ele.isupper():
        uc+=1
print(f'upper count is {uc}')
print(f'lower count is {lc}')
'''
#Python Program to Count the Number of Digits and Letters in a String 14
'''
s=input()
dc=0
lc=0
for ele in s:
    if ele.isalnum():
        if ele.isdigit():
            dc+=1
        else:
            lc+=1
print(dc)
print(lc)
'''
#15 16✖️
#Python Program to Check if the Substring is Present in the Given String 17
'''
s=input()
ss=input()
c=0
for ip in range(len(s)): #(len(s)-len(ss)+1)
    if ss == s[ip:ip+len(ss):1]:
        c+=1
print(c)
'''
#Python Program to Find Common Characters in Two Strings 18
'''
s=input('string : ')
ss=input('sub string : ')
sett=set()
for ele in s:
    if ele in ss:
        sett.add(ele)
print(sett)
'''
#Python Program to Print All Letters Present in Both Strings 19
'''
s1=input()
s2=input()
ans=set(s1)
ans.update(s2)
for ele in ans:
    print(ele)

s1=input()
s2=input()
l=list(set(s1)|set(s2))
for ele in l:
    print(ele)
'''
#Python Program that Displays which Letters are in First String but not in Second 20
'''
s=input()
ss=input()
l=[set(s)-set(ss)]
for ele in l:
    print(ele)
'''
#Python Program that Displays Letters that are not Common in Two Strings 21
'''
s1=input()
s2=input()
sym_diff=set(s1)^set(s2)
for ele in sym_diff:
    print(ele)
'''
#Python Program to Create a New String Made up of First and Last 2 Characters 22
'''
s=input('enter str : ') #hello  helo-->01 len(s)-->5-1-->4 len(s)-->5-2-->3
ns=''
for ip in range(len(s)):
    if ip== 0 or ip==1 or ip==len(s)-1 or ip==len(s)-2:
        ns+=s[ip]
print('New string is : ')
print(ns)
'''
#Python Program to Find the Larger String without using Built-in Functions 23
'''
s1=input('str 1 : ')
s2=input('str 2 : ')
c1=0
c2=0
for ele1 in s1:
    c1+=1
for ele2 in s2:
    c2+=1
if c1>c2:
    print('lengthiest word is ',s1)
else:
    print('lengthiest word is ',s2)
'''
#Python Program to Swap the First and the Last Character of a String 24
'''
def swap(s):
    return s[-1]+s[1:len(s)-1:1]+s[0]
ss=input('enter string')
print(swap(ss))
'''
#Python Program to Sort Hyphen Separated Sequence of Words in Alphabetical Order 25
# sumanth-yadav-chittoor-->chittoor-sumanth-yadav
'''
s=input()
hs=list(sorted(s.split('-')))
#hss=['ram','sita','hanuma','lanka']
ans='-'.join(hs)
print(ans)
'''
#Python Program to Count the Occurrences of Each Word in a String 26
'''
s=input()
ss=input()
ans=s.split()
c=0
for ele in ans:
    if ele==ss:
        c+=1
print(c)
'''
#Python Program to Count Number of Vowels in a String using Sets 27
'''
s=input()
se={'A',"E",'I','O','U','a','e','i','o','u'}
c=0
for i in s:
    if i in se:
        c+=1
print(c)
'''
#Python Program to Check if a Given String is Palindrome 28
'''
s=input('enter pali : ')
if s==s[-1::-1]:
    print('palindrome')
else:
    print('not palindrome')
'''
#Python Program to Check whether two Strings are Anagrams 29
'''
s1=input()
s2=input()
if sorted(s1)==sorted(s2):
    print('Anagram')
else:
    print('Not Anagaram')
'''
#Python Program to Check whether a String is Palindrome or not using Recursion 30
'''
def recursion(s):
    if s=='':
        return s
    else:
        return recursion(s[1::])+s[0]
        
s=input('enter str : ')
if s==recursion(s):
    print('palindrome')
else:
    print('not palindrome')
'''
#Python Program to Find All Odd Palindrome Numbers in a Range without using Recursion 31
'''
n=int(input())
for i in range(1,n+1,2):
    dummy=i
    ans=0
    while dummy>0: 
        rem=dummy%10
        dummy//=10
        ans=ans*10+rem
    if ans==i:
        print(ans)
'''
