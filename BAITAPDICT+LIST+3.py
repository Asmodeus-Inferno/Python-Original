dssv=[]
n=int(input("nhập số lượng thí sinh: "))
for i in range(n):
    thisinh={"SBD":"","Điểm toán":"","Điểm văn":""}
    for j in thisinh:
        if(j=="SBD"):
            print("nhập vô số báo danh")
            while True:
             x=input()
             if(len(x)>5 or len(x)<5):
               continue
             else:
                break
        elif(j=="Điểm toán" or j=="Điểm văn"):
            print("nhập điểm",j,":",end="")
            while True:
               x=float(input())
               if(x<0.0 or x>10.0):
                  continue
               else:
                  break
        thisinh[j]=x 
    dssv.append(thisinh) 
print(dssv)
s=0
boolean=False
for i in range(n):
  if(dssv[i]["Điểm toán"]+dssv[i]["Điểm văn"]>10):
    print("danh sách thí sinh có điểm >10 thứ ",i+1," : ",dssv[i])
    boolean=True     
  elif(dssv[i]["Điểm toán"]==0 or dssv[i]["Điểm văn"]==0):
     print("danh sách học sinh bị điểm liệt thứ",i+1,":",dssv[i])
     boolean=True
  
if(boolean==False):
   print("Ko có thí sinh nào có tổng điểm>10 và điểm liệt(0) ")