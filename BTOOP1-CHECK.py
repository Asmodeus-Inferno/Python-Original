class QuanLyMonHoc:
    def __init__(self,mamonhoc, tenmonhoc, sotinchi):
        self.mamonhoc=mamonhoc
        self.tenmonhoc=tenmonhoc
        self.sotinchi=sotinchi

    def hienthiMH(self):
        print("Ma mon hoc:",self.mamonhoc)
        print("Ten mon hoc:",self.tenmonhoc)
        print("So tin chi:",self.sotinchi)
        

dsMH=[]

def nhapDSMH():
    n=int(input("nhập vào số lượng môn học: "))
    for i in range(n):
        mamonhoc=input("Nhap vao ma mon hoc: ")
        tenmonhoc=input("Nhap vao ten mon hoc: ")
        sotinchi=input("Nhap vao so tin chi: ")
        mh=QuanLyMonHoc(mamonhoc, tenmonhoc, sotinchi)
        dsMH.append(mh)
def hienthiDSMH():
   print("Danh sach mon hoc la: ")
   for i in range(len(dsMH)):
       print("Thong tin mon hoc",i+1)
       dsMH[i].hienthiMH()
def themMH():
      print("nhap vao thong tin mon hoc can them:")
      mamonhoc=input("nhap vao ma mon hoc: ")
      tenmonhoc=input("nhap vao ten mon hoc: ")
      sotinchi=input("nhap vao so tin chi: ")
      mh =QuanLyMonHoc(mamonhoc,tenmonhoc,sotinchi)
      dsMH.append(mh)    
def xoaMH():
    x=input("nhap vao ma mon hoc can xoa:")
    for mh in dsMH:
        if(mh.mamonhoc==x):
           dsMH.remove(mh)
def timkiem(Thongtin):
    ok=0
    for i in range(len(dsMH)):
        if(dsMH[i].mamonhoc==Thongtin or dsMH[i].tenmonhoc==Thongtin or dsMH[i].sotinchi==Thongtin):
            dsMH[i].hienthiMH()
            ok=1
    if(ok==0):
      print("ko tìm thấy")
def ghiDSMHVaoTep():
      with open("MonHoc.txt","w") as file:
          n=len(dsMH)
          file.write(str(n)+"\n")
          for i in range(n):
              file.write(dsMH[i].mamonhoc + "\n")
              file.write(dsMH[i].tenmonhoc + "\n")
              file.write(dsMH[i].sotinchi + "\n")
def docDSMHATuTep():
     with open("MonHoc.txt","r") as file:
         n=int(file.readline())
         for i in range(n):
             print("Ma mon hoc: ",file.readline())
             print("Ten mon hoc: ", file.readline())
             print("So tin chi: ",file.readline())               
                    
def main():
   
    # hienthiDSMH()
    
    # docDSMHATuTep()
    
    # # xoaMH()
    # # hienthiDSMH()
    
    while True:
        print()
        print("1.Nhap danh sach mon hoc")
        print("2.Doc danh sach mon hoc tu tep")
        print("3.Hien thi danh sach mon hoc")
        print("4.Them mot mon hoc moi")
        print("5.Xoa mot mon hoc them ma")
        print("6.Tim kiem mon hoc")
        print("7.Luu va thoat")
       
        luachon=int(input("Moi ban nhap chuc nang(1-7): "))
        if(luachon==1):
              nhapDSMH()
              input()
        elif(luachon==2):
            docDSMHATuTep()
            input()
        elif(luachon==3):
            hienthiDSMH()
            input()
        elif(luachon==4):
            themMH()
            print("Danh sách môn học sau khi thêm: ")
            hienthiDSMH()
            input()
        elif(luachon==5):
            xoaMH()
            print("Danh sach mon hoc sau khi xoa ma")
            hienthiDSMH()
            input()
        elif(luachon==6):
            Thongtin=input("Moi ban nhap vao thong tin can tim: ")
            timkiem(Thongtin)
            input()   
        elif(luachon==7):
             ghiDSMHVaoTep()
             break
main()   
   
 
    
            