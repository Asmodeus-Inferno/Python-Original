#bài1
import math
a=[4,2,6,7,9,8]
n=len(a)
for i in range(n//2):
 tmp=a[i]
 a[i]=a[n-1-i]
 a[n-1-i]=tmp
print(a)
#bài 2 
b=[]
n1=int(input("Nhập n: "))
for i in range(n1):
 print("Nhập phần tử thứ ",i+1," : ",end="")
 x=int(input())
 b.append(x)
P=0
x=int(input("Nhập x: "))
for i in range(n1):
 P+=b[i]*math.pow(x,i)
print("P=",P) 
#bài 3
doanhso=[]
n=int(input("Nhập n:" ))
for i in range(n):
 print("Nhập doanh số bán hàng thứ ",i+1," : ",end="")
 x=int(input())
 doanhso.append(x)
doanhso1=sorted(doanhso)
print(doanhso1)

tbds=sum(doanhso)/n
print("trung binh doanh so cac cua hang: ",tbds)
print("doanh so ban hang lon nhat",max(doanhso))
print("doanh so ban hang be nhat",min(doanhso))