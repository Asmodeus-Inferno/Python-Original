import math
a=float(input("Nhap vao diem thi : "))
if(a>=0 and a<=10):
 if(a<5):
    print("yeu")
 elif (a>=5 and a<7):
    print("trung binh")
 elif(a>7 and a<8):
    print("kha")
 elif(a>=8 and a<9):
    print("gioi")
 elif(a>=9 and a<=10):
    print("xuat sac")        
else:
   print("ban nhap lai")  
a1=input("Nhap vao so a1 : ")
b1=input("Nhap vao so b1 : ")
a1=int(a1)  #ép kiểu
b1=int(b1)  #ép kiểu
if(a1!=0):
   x=-b1/a1
   print("x=",x)
elif(a1==0):
 if(b1==0):
    print("vo so nghiem")
 if(b1!=0):
    print("vo nghiem")
a2=float(input("a2= "))
b2=float(input("b2= "))
c2=float(input("c2= "))

if(a2!=0):
   delta=math.pow(b2,2)-4*a2*c2
   if(delta>0):
      x1=(-b2+math.sqrt(delta))/(2*a2)
      x2=(-b2-math.sqrt(delta))/(2*a2)
      print("x1=",x1)
      print("x2=",x2)
   elif(delta==0):
      x1=x2=-b2/(2*a2)
      print("x1=x2=",x1)
   else:
      print("phuong trinh vo nghiem ")
else:
   if(b2!=0):
         x1=-c2/b2
         print("x= ",x1)
   else:
      if(c2==0):
         print("pt bac nhat vo so nghiem")
      else:
         print("phuong trinh vo nghiem")        

    


