'''def func():
    print("hello world")
x=func
print(x)
x()
'''
"""def test():
    print(15)
my_list=[10,12,13,test()]
print(my_list)

my_list2=[10,12,13,test]
x=my_list2[-1]
x()
"""

"""def test(x,y):
    print(x,y)
    print(x(y))
test(len, "hello world")"""

# important for first_class
"""def sq(n):
    return n*n


def cube(a,b):
    print("a:",a,"b:",b)
    print(a(b)*b)
cube(sq,5)"""



def pay_by_upi(amount):
    print("paid rs:",amount,  "using upi")


def pay_by_card(amount):
    print("paid rs:",amount,  "using card")
payments ={"upi":pay_by_upi, "card":pay_by_card}

payments["upi"](500)
payments["card"](1200)


#lambda,map,filter (high order function),difference between for loop and while loop