#creating an array
'''import array as arr
a=arr.array('i',[1,2,3,4,5,])
print(a)'''
#append
'''import array as arr 
a=arr.array('i',[1,2,3,4,5])
a.append(6) 
print(a)'''
#insert
'''import array as arr 
a=arr.array('i',[1,2,3,4,5]) 
a.insert(3,6) 
print(a)'''
#pop
'''import array as arr 
a=arr.array('i',[1,2,3,4,5]) 
a.pop() 
print(a)'''
#extend
'''import array as arr 
a=arr.array('i',[1,2,3,4,5]) 
b=arr.array('i',[1,2,5,6,7]) 
a.extend(b) 
print(a)'''
#count
'''import array as arr 
a=arr.array('i',[1,2,3,4,5,6,5,8]) 
b=a.count(5) 
print(b)'''
#index
'''import array as arr 
a=arr.array('i',[1,2,3,4,5,6,5,8]) 
b=a.index(5) 
print(b)'''
#reverse
''''import array as arr 
a=arr.array('i',[1,2,3,4,5,6,5,8]) 
a.reverse() 
print(a)'''
#sort
'''import array as arr 
a=arr.array('i',[1,2,3,4,5,6,5,8]) 
a.sort() print(a) 
a.sort()(reverse=True) 
print(a)'''
#id
'''import array as arr 
a=arr.array('i',[1,2,3,4,5,6,5,8]) 
b=a print(id(a)) 
print(id(b))'''
#TCS QUESTIONS IMPORTANT
#SMALLEST NUMBER
'''n=int(input()) 
a=list(map(int,input().split())) 
s=a[0] 
for i in a: 
    if i<s: 
        s=i 
print(s)'''
#LARGEST
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=a[0] 
for i in a: 
    if i>s: 
        s=i 
print(s)'''
#2nd SMALLEST NUMBER
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=a[0] 
a.sort() 
print(a[1])'''
#madam model
'''n=int(input()) 
a=list(map(int,input().split())) 
s=a[0] 
s1=a[1] 
for i in a: 
    if i<s: 
        s=i 
    elif i<s1 and i!=s: 
        s1=i 
print(s)'''
#2nd largest
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=a[0] 
a.sort()
print(a[-2])'''
#reverse
'''a=list(map(int,input().split())) 
print(a) 
s=a[::-1] 
print(s)'''
#frequency of an element
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=[] 
for i in a: 
    if i not in s: 
        print(i,a.count(i)) 
        s.append(i)'''
#Removing duplicates
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
b=set(a) 
c=list(b) 
print(c)'''
#madam model
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=[] 
for i in a: 
    if i not in s: 
        s.append(i) 
print(s)'''
#Rotate Array by k positions
'''n=int(input()) 
a=list(map(int,input().split())) 
k=int(input()) 
b=(a[-k:]) 
c=(a[:-k]) 
d=b+c 
print(d)'''
#Repeating element
'''n=int(input()) 
a=list(map(int,input().split())) 
print(a) 
s=[] 
for i in a: 
    if i not in s: 
        s.append(i) 
    else: 
        print(i,end=" ")'''
#non repeating elements
'''a = list(map(int, input().split()))

for i in a:
    if a.count(i) == 1:
       print(i)'''
#left sum and right equal sum
'''n=int(input()) 
a = list(map(int, input().split())) 
print(a) 
for i in a: 
    l=sum(a[i:]) 
    r=sum(a[:i+1]) 
    if l==r: 
        print(i) 
        break '''