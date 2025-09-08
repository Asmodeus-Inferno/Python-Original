class QuanLyMonHoc:
    def __init__(self,mamonhoc, tenmonhoc, sotinchi):
        self.mamonhoc=mamonhoc
        self.tenmonhoc=tenmonhoc
        self.sotinchi=sotinchi
    
       
dsMH=[]
n=int(input("nhập vào số lượng môn học: "))
for i in range(n):
 mamonhoc=input("nhap vao ma mon hoc: ")
 tenmonhoc=input("nhap vao ten mon hoc: ")
 sotinchi=input("nhap vao so tin chi: ")
 sv=QuanLyMonHoc(mamonhoc,tenmonhoc,sotinchi)
 dsMH.append(sv)      
print(dsMH)
