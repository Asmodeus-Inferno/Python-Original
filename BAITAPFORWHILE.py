#tính s=x^2+x^4+...+x^^2n
#tính số tiền
#ước chung lớn nhất của 2 số
import math
s=0
n=int(input("Nhập vào n : "))
x=int(input("Nhập vào x : "))
for i in range(2,2*n+1,1): 
 if(i%2==0):
  s=s+math.pow(x,i)

print("tong la: ",s)

tongtien=10000000
for i1 in range(1,61,1):
 laihangthang=tongtien*0.01
 tongtien=tongtien+laihangthang
print("lai hang  sau 5 nam la: ",(round(tongtien,0)))

#ucln(for and while)
c=int(input("Nhập vào c : "))
d=int(input("Nhập vào d : "))

if(c<d):
 for i2 in range(c,0,-1):
   if(c%i2==0 and d%i2==0):
    break
 print("uoc chung lon nhat la:",i2)
else:
  for i2 in range(d,0,-1):
   if(c%i2==0 and d%i2==0):
    break
  print("uoc chung lon nhat la:",i2)
   
while(c!=d):
 if(c>d):
  c-=d
 else:
  d-=c

print("ucln while 1 :",c)

while(c*d!=0):
 if(c>d):
  c%=d
 else:
  d%=c

print("ucln while 2 :",c+d)

#gio,phut,giay
h = int(input("Nhap gio: "))
m = int(input("Nhap phut: "))
s = int(input("Nhap giay: "))
 
k = int(input("Nhap so giay cong them: "))
totalS = s + k
 
while(totalS >= 60):
    m += totalS // 60
    totalS -=(totalS // 60) * 60
 
while(m >= 60):
    h += m // 60
    m -= (m // 60) * 60
 
print(h, m, totalS)
 
n=int(input("nhap vao n:"))
xx=n
zz=n
count=0
ss=0
while(xx!=0):
 tachso=xx%10
 ss=ss+tachso
 count+=1
 xx=xx//10
print(n,"co",count,"chu so")
print("tong cac chu so la:",ss) 


       



  