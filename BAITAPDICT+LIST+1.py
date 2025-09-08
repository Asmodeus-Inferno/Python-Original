n=int(input("nhap vao so luong sinh vien: "))
DSSV=[]

for i in range(n):
    #tao ra 1 bien sv kieu tu dien co key Ma,Ten,Lop va gia tri rong 
    sv={"Ma": "","Ten":"","Lop":""}
    for j in sv:
        # c1: print("Nhap",j,":",end="") 
        x=input("nhập"+j+":") #print thường sài dấu phẩy,input thường sài dấu +
        sv[j]=x
    DSSV.append(sv)

for i in range(n):
    print("thong tin cua sinh vien",i+1)
    print("Ma:",DSSV[i]["Ma"],",","Ten:",DSSV[i]["Ten"],",","Lop:",DSSV[i]["Lop"])
