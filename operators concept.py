Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#arthematic
a=3
b=6
print(a+b)
9
print(a-b)
-3
print(a*b)
18
print(a//b)
0
print(a/b)
0.5
print(a**b)
729
print(a%b)
3
a=4
b=8
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
12
print(a)
12
a-=b
a
4
a*=
SyntaxError: invalid syntax
a*=2
a
8
a//=
SyntaxError: invalid syntax
a//=2
print(b+=a)
SyntaxError: invalid syntax
a=4
b=9
a<b
True
b>a
True
a>b
False
b>a
True
b<a
False
a!b
SyntaxError: invalid syntax
a!
SyntaxError: invalid syntax
a!=
SyntaxError: invalid syntax
a!=b
True
b!=a
True
a*b
36
#logical
a=4
b=2
a<b and b>a
False
a<b and b<a
False
a> and b<a
SyntaxError: invalid syntax
a>b and b<a
True
>>> a>=b and b<=a
True
>>> a!=b and b!=a
True
>>> #identity
>>> a=5
>>> if type(a) is int:
...     print("true")
... 
...     
true
>>> a=6.7
>>> if type(a) is float:
...     print("it is not float")
... 
...     
it is not float
>>> #membership
>>> a=3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 in a:
...     print(20)
... 
...     
>>> 
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> #bitwise
>>> #&
>>> a=4
>>> b=3
>>> &b
SyntaxError: invalid syntax
>>> a&b
0
>>> bin(4)
'0b100'
>>> bin(3)
'0b11'
