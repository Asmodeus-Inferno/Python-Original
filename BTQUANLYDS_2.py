import os,sys
from math import *
os.system("cls")

class QuanlyGiangVien:
    def __init__(self,magiangvien,tengiangvien,trinhdo,tuoi,sotiet):
        self.magv=magiangvien
        self.tengv=tengiangvien
        self.trinhdo=trinhdo
        self.tuoi=tuoi
        self.sotiet=sotiet
    def hienthithongtinGV(self):
           print("ma giang vien: ",self.magv)
           print("ten giang vien: ",self.tengv)
           print("trinh do: ",self.trinhdo)
           print("tuoi: ",self.tuoi)
           print("tong so tiet giang trong 1 nam: ", self.sotiet)
dsgv=[]

def nhapgiangvien():
     n=int(input("nhap so luong giang vien: "))
     for i in range(n):
          print("giang vien thu",i+1," : ")
          magv=input("nhap ma giang vien: ")
          tengv=input("nhap ten giang vien: ")
          trinhdo=input("nhap trinh do: ")
          tuoi=input("nhap tuoi: ")
          sotiet=input("nhap tong so tiet giang trong 1 nam:  ")
          gv=QuanlyGiangVien(magv,tengv,trinhdo,tuoi,sotiet)
          dsgv.append(gv)
def hienthiDS():
     for i in range(len(dsgv)):
       print("giang vien thu ", i+1,": ")
       dsgv[i].hienthithongtinGV()
def ghivadocfile():
     with open("GV.txt","a") as file:
          for i in range(len(dsgv)):
           file.write("ma giang vien: "+ dsgv[i].magv + "\n")
           file.write("ten giang vien: "+ dsgv[i].tengv + "\n")
           file.write("trinh do: "+ dsgv[i].trinhdo + "\n")
           file.write("tuoi: "+ dsgv[i].tuoi + "\n")
           file.write("tong so tiet giang trong 1 nam: "+ dsgv[i].sotiet + "\n")
           print("ghi file thanh cong")
     with open("GV.txt","r") as file:
         for x in file.readlines():
             print(x,end="")
def sua():
    madesua=input("nhap vao ma can sua: ")
    for i in range(len(dsgv)):
        if(dsgv[i].magv==madesua):
            dsgv[i].magv=input("nhap ma giang vien: ")
            dsgv[i].tengv=input("nhap ten giang vien: ")
            dsgv[i].trinhdo=input("nhap trinh do: ")
            dsgv[i].tuoi=input("nhap tuoi: ")
            dsgv[i].sotiet=input("nhap tong so tiet giang trong 1 nam:  ")
    print("danh sach sau khi sua: ")
    hienthiDS()  
def them():
    magv=input("nhap ma giang vien: ")
    tengv=input("nhap ten giang vien: ")
    trinhdo=input("nhap trinh do: ")
    tuoi=input("nhap tuoi: ")
    sotiet=input("nhap tong so tiet giang trong 1 nam:  ")
    gv=QuanlyGiangVien(magv,tengv,trinhdo,tuoi,sotiet)
    dsgv.append(gv)
    print("danh sach sau khi them: ")
    hienthiDS()
def xoa():
    code=input("nhap vao ma can xoa: ")
    check=0
    for i in range(len(dsgv)):
        if(dsgv[i].magv==code):
            dsgv.remove(dsgv[i])
            check=1
    if(check==0):
        print("ma nay khong ton tai")        
    print("danh sach sau khi xoa: ")
    hienthiDS()        
def tinhtien():
        s1="tien sy"
        s2="thac si"
        s3="cu nhan"
        s=0
        check=0
        for i in range(len(dsgv)):
            if(dsgv[i].trinhdo.lower()==s1.lower()):
              s=int(dsgv[i].sotiet)*10000
              print("tong tien cua giang vien bang tien sy co ma",dsgv[i].magv, ":",s)
            elif(dsgv[i].trinhdo.lower()==s2.lower()):
              s=int(dsgv[i].sotiet)*7000
              print("tong tien cua giang vien bang thac si co ma",dsgv[i].magv, ":",s)
            elif(dsgv[i].trinhdo.lower()==s3.lower()):
              s=int(dsgv[i].sotiet)*5000
              print("tong tien cua giang vien bang cu nhan co ma",dsgv[i].magv, ":",s)
            check=1
        if(check==0):
            print("khong co du lieu")                
def main():
     while True:
        print()
        print("1.Nhap thong tin giang vien tu ban phim")
        print("2.Ghi va Doc quan ly sach tu file")
        print("3.Sua thong tin giang vien tu ma giang vien nhap vao")
        print("4.Them 1 giang vien")
        print("5.Xoa  1 giang vien")
        print("6.Tinh tong so tien thanh toan cua giang vien")
        print("7.Thoat")
       
        luachon=int(input("Moi ban nhap chuc nang(1-7): "))
        if(luachon==1):
              nhapgiangvien()
              input()
        elif(luachon==2):
            ghivadocfile()
            input()
        elif(luachon==3):
            sua()
            input()
        elif(luachon==4):
            them()
            input()
        elif(luachon==5):
            xoa()
            input()
        elif(luachon==6):
            tinhtien()
            input()   
        elif(luachon==7):
             os.system("cls")
             print("xin chao va hen gap lai")
             break   
main()                                                      
