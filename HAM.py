#def ten_ham([<ds_tham_so]):
# <ds_cac_lenh>
#return 
def giaiThua(a):
    gt=1
    for i in range(1,a+1):
      gt*=i
    return gt  
#tổ hợp chập k của n se bang
#n! / (k!*(n-k)!)
kq=giaiThua(5)/(giaiThua(3)*giaiThua(5-3))
print(kq)
def UCLN(a,b):
  if(b>a):
   temp=a
   a=b
   b=temp
  for i in range(a,0,-1):
   if(a%i==0 and b%i==0):
      return i
      break
cc=UCLN(10,3)    
print(cc)
def Max(a,b):
  if a>b:
    print("Max=",a)
  else:
    print("Max=",b)
Max(10,20)   
#truyen tham so mac dinh
import math
def dientiechHinhTron(r=1):
  s=math.pi * r *r
  return s
def main():
    print("dien tich hinh tron la:",dientiechHinhTron())
main()
#truyền tham số các giá trị bắt buộc 
def hoanVi(a,b):
  a, b=b, a
  return a, b
def main():
    print(hoanVi(10,20))
main()    
#truyen vao tham so tu khoa
def tinhDienTichHCN(a,b):
  s=a*b
  return s
def main():
  print("dien tich hinh chu nhat la:",tinhDienTichHCN(a=4,b=5))
#Truyen tham so tuy y    
#Tim gia tri lon nhat trong cac gia tri nhap vao tu ban phim  

def MaxGT(*a):
     n=len(a)
     if(n==0):
       return
     else:
        max=a[0]
        for i in range(1,n):
         if(max < a[i]):
          max=a[i]
     return max
def main():
  print("gia tri lon nhat la:",MaxGT(2,3,4,5,1,7,10))
  
main()    