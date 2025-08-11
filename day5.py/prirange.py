def is_prime(m):
    is_prime=True
    if n<=1:
        is_prime=False
    else:
        for i in range(2,int(n**0.5)+1):
            if n%i==0:
                is_prime=False
                break
    if is_prime:
        print(n,"is a prime")
m=int(input())
n=int(input())
if m>n:
    print("enter a valid range")
elif (m<=0 and n<=1):
    print("No prime in this range")
else:
    for i in range(m,n+1):
        is_prime(i)




def add(x,y):
    return(x+y)

a=int(input())
b=int(input())
c=add(a,b)
print(c)


def add(x,y):
    print(x+y)

a=int(input())
b=int(input())
c=add(a,b)
print(c)



def greet(arg_1="Hi",arg_2="Sreelatha"):
          print(arg_1+" "+arg_2)
greeting=input()
name=input()
greet(arg_2=name)



def add(a):
    if a==9:
        return 9
    a=a+2
    add(a)
add(1)


def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
n=int(input())
print(fact(n))


def fact(n):
    if n==1:
        return 1
    return n+fact(n-1)
n=int(input())
print(fact(n)) 



def fibb(n):
    if n<=0:
        return 0
    if n==1:
        return 1
    return fibb(n-1)+fibb(n-2)
n=int(input())
for i in range(n):
    print(fibb(i))


var=None
print(type(var))
          

n=int(input())
for i in range(1,n):
    print(i)

n=int(input())
c=tuple("range(1,n)")
print(c)

n=int(input())
for i in range(1,n):
    if i  not in [3,4]:
        print(i)


























