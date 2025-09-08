#xay dung ham tim so nguyen to va in ra tat ca so nguyen to tu 2 den 100
def songuyento(a):
    check=True
    for i in range(2,a):
        if(a%i==0):
            check=False
    return check
print("các số nguyên tố từ 2 đến 100 là: ")
a=2      
while(a<=100):
 if(songuyento(a)):
    print(a,"",end="")
 a=a+1 

def SwapAver(a,b):
     aver=(a+b)/2
     if(aver>=9):
         print("xuất sắc")
     elif(aver>=8 and aver<9):
         print("giỏi")
     elif(aver>=7 and aver<8):
         print("Khá")
     elif(aver>=5 and aver<7):
         print("Trung Bình")
     elif(aver<5):
         print("Yếu")               

dshs=[]
n=int(input("nhập vào số lượng: "))
for i in range(n):
   hs={"Mã học sinh":"","Tên học sinh":"","Điểm toán":"","Điểm tiếng việt":""}
   for j in hs:
     if(j=="Mã học sinh" or j=="Tên học sinh"):
      while True:
        print("nhập vào",j,":",end="")
        x=input()
        if(len(x.strip())>0):
          break  
     elif(j=="Điểm toán" or j=="Điểm tiếng việt"):
      while True:
        print("nhập vào",j,":",end="")
        x=input()
        if(len(x.strip())>0 and 0<float(x)<=10):
          break
        else:
           continue
     hs[j]=x
   dshs.append(hs)
for i in range(n):
    print(dshs[i])
    print("Xếp loại",dshs[i]["Tên học sinh"]," : ",end="")
    SwapAver(float(dshs[i]["Điểm toán"]),float(dshs[i]["Điểm tiếng việt"]))

