n=int(input("nhập so luong phan tu n: "))
DSMH=[]
for i in range(n):
 hanghoa={"Ten hang":"","So luong": "","Gia ban":""}
 for j in hanghoa:
     print("nhap vao",j,": ",end="")
     x=input()
     hanghoa[j]=x
 DSMH.append(hanghoa)
s=0 
for i in range(n):
 s=s+int(DSMH[i]["So luong"])
print("tổng số lượng hàng là: ",s)
for i in range(n):
 y=int(DSMH[i]["So luong"])
 if(y<10):
  print("Thông tin hàng hóa <10 thứ",j,":",DSMH[i])
 elif(y>60):
  print("Thông tin hàng hóa >60 thứ",j,":",DSMH[i])
 
