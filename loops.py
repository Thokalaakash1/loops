#loops
#for,while,ramge,break,continue,pass
'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=[10,30,40,70,90]
for i in a:
    print(i,end=",")'''


'''a=(3,4,5,6,7)
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a={4,5,6,7,8,9}
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''


'''a={"year":2026,"month":5,"date":7}
for i in a:
    print(i)
for i in d.keys():
    print(i)
    print(type(a))
    print(type(i))
for i in d.values():
    print(i)
    print(type(d))
    print(type(i))
for i in d.items():
    print(i)
    print(type(d))
    print(type(i))'''


'''a="codegnan"
for i in a:
    print(i,end=" ")
    print(type(a))
    print(type(i))'''


'''a=["apple","banana","mango"]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[3,2.3,"akash",1+2j,True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=["codegnan","python","course"]
b=[]
for i in a:
   c=i.upper()
   d=b.append(c)
print(b)'''

'''a=["codegnan","python","course"]
b=str(a)
c=b.upper()
print(c)'''

'''a=10
while a<1:
    print("true")'''

'''a=20
while a>1:
    print(a)'''

'''a=20
while a>=1:
    print(a)
    a=a-1'''

'''a=30
while a>1:
    a=a-1
    print(a)'''

'''a=20
while a>4:
    a=a-1
print(a)'''

'''a=10
while a>4:
    print(a)
    a+=1'''

'''a=1
while a<10:
    print(a)
    a+=1'''

'''a=10
while a>1:
    print(a)
    a-=1'''

'''while True:
    a=int(input("enter age:- "))
    if a>=18:
        print("elgible for voting")
    else:
        print("not elgible for voting")'''

#range
#start-stop-step
'''for i in range(10):
    print(i)


for i in range(1,16):
    print(i)


for i in range(5,26):
    print(i)'''

'''for i in range(2,19,2):
    print(i)

for i in range(0,28,3):
    print(i)

for i in range(5,46,5):
    print(i)'''
#grades
'''while True:
    marks=int(input())
    if marks in range(91,101):
        print("Grade-A")
    elif marks in range(81,91):
        print("Grade-B")
    elif marks in range(71,81):
        print("Grade-c")
    elif marks in range(50,71):
        print("Grade-D")
    else:
        print("Fail")'''

#break
'''a=30
while a>5:
    print(a)
    a=a-1
    if a==15:
        break'''

'''a=30
while a>5:
    a=a-1
    if a==15:
        break
    print(a)'''

'''for i in range(19):
    if i==10:
        break
    print(i)'''

'''a="python"
if a=="h":
    break#error

a="python"
for i in a:
    if i=="h":
        break
    print(i)'''

#continue
'''a=20
while a>1:
    print(a)
    a=a-1
    if a==10:
        continue'''#doesn't skip value

'''a=20
while a>1:
    print(a)
    a=a-1
    if a==10:
        continue
    print(a)'''

'''for i in range(15):
    if i==12:
        continue
    print(i)

a="python"
for i in a:
    if i=="h":
        continue
    print(i)'''

#pass
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        pass

for i in range(5):
    if i==2:
        pass
    print(i)'''


    
    




    



