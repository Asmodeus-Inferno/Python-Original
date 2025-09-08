import math 
x=0.501
f=math.pow(math.e,x)-x
f1=math.e**x-x
print(round(f,2)) #round làm tròn chũ số hàng thập phân
print(round(f1,2)) #ket qua nhu nhau
a=int(input("Enter x: "))
x1=a**2
x2=a**3
x3=a**4
print(x1,x2,x3)

f=int(input("Enter f: "))
c=(f-32)/1.8
print(round(c,2))

e=input("nhap vao chuoi e : ")
res=""
if len(e) <2 : 
    res= ""
else: 
    s1=e[0:2]
    s2=e[-2:]
    res=e[0:2]+e[-2:]   
    print(res)
