import os,sys
from math import *
os.system("cls")

class Sach:
    def __init__(self,masach,tensach,nhaxb,soluong,sodamuon,theloai):
        self.masach=masach
        self.tensach=tensach
        self.nhaxb=nhaxb
        self.soluong=soluong
        self.sodamuon=sodamuon
        self.theloai=theloai
    def hienthisach(self):
        print("ma sach: ",self.masach)
        print("ten sach: ",self.tensach)
        print("nha xuat ban: ",self.nhaxb)
        print("so luong: ",self.soluong)
        print("so da muon: ",self.sodamuon)
        print("the loai: ",self.theloai)

qls=[]

def nhapthongtin():
     n=int(input("nhap vao so luong sach: "))
     for i in range(n):
      masach=input("nhap vao ma sach: ")
      tensach=input("nhap vao ten sach: ")
      nhaxb=input("nhap vao nha xuat ban: ")
      soluong=input("nhap vao so luong: ")
      sodamuon=input("nhap vao so luong da muon: ")
      theloai=input("nhap vao the loai: ")
      sach=Sach(masach,tensach,nhaxb,soluong,sodamuon,theloai)
      qls.append(sach) 
def hienthiDS():
      for i in range(len(qls)):
          print("thong tin sach",i+1)
          qls[i].hienthisach()
def hienthiDSc2(qls):
    n=len(qls())
    for i in range(n):
        print(f"Ma sach: {qls[i].masach}") 
        print(f"Ten sach: {qls[i].tensach}") 
        print(f"Nha xuat ban: {qls[i].nhaxb}") 
        print(f"So luong: {qls[i].soluong}") 
        print(f"So da muon: {qls[i].sodamuon}") 
        print(f"The loai: {qls[i].theloai}")          

def ghivadocfile():
    with open("quanlysach.txt","a") as file:
        for i in range(len(qls)):
            file.write(f"Sach Thu {i+1} : \n")
            file.write("ma sach: " + qls[i].masach + "\n")
            file.write("ten sach: " + qls[i].tensach + "\n")
            file.write("nha xuat ban: "+ qls[i].nhaxb + "\n")
            file.write("so luong: "+ qls[i].soluong + "\n")
            file.write("so da muon: "+ qls[i].sodamuon + "\n")
            file.write("the loai: "+ qls[i].theloai + "\n")
            print("ghi file thanh cong")

    with open("quanlysach.txt","r") as file:
        for sach in file.readlines():
            print(sach,end="")      
def sua():
    masach=input("nhap vao ma sach can sua thong tin: ")
    for i in range(len(qls)):
        if(qls[i].masach==masach):
            qls[i].masach=input("sua lai ma sach: ")
            qls[i].tensach=input("sua lai ten sach: ")
            qls[i].nhaxb=input("sua lai nha xuat ban: ")
            qls[i].soluong=input("sua lai so luong: ")
            qls[i].sodamuon=input("sua lai so da muon: ")
            qls[i].theloai=input("sua lai the loai: ")
    print("danh sach sau khi sua: ")
    hienthiDS()        
def them():
       masach=input("nhap vao ma sach: ")
       tensach=input("nhap vao ten sach: ")
       nhaxb=input("nhap vao nha xuat ban: ")
       soluong=input("nhap vao so luong: ")
       sodamuon=input("nhap vao so luong da muon: ")
       theloai=input("nhap vao the loai: ")
       sach1=Sach(masach,tensach,nhaxb,soluong,sodamuon,theloai)
       qls.append(sach1)
       print("danh sach sau khi them moi: ")
       hienthiDS()            
def xoa():
     maxoa=input("nhap vao ma sach can XOA thong tin: ")
     check=0
     for i in range(len(qls)):
        if(qls[i].masach==maxoa):
            qls.remove(qls[i])
            check=1
     if(check==0):
            print("ma nay khong ton tai")    
     print("danh sach sau khi xoa: ")
     hienthiDS()
def timkiem():
    
        print("a.Ma sach")
        print("b.Ten sach")
        print("c.Nha xuat ban")
        while True:
          choice=input("chon a hay b hay c ? : ")
          if( choice=="a" or choice=="b" or choice=="c" or choice=="A" or choice=="B" or choice=="C"):
              break    
          else:
              continue
        if(choice=="a" or choice=="A"):
            masach=input("nhap vao ma sach can tim kiem: ")
            check=0
            for i in range(len(qls)):
                if(qls[i].masach==masach):
                    qls[i].hienthisach()
                    check=1 
            if(check==0):
                    print("ma can tim kiem khong ton tai")     
        elif(choice=="b" or choice=="B"):
            tensach=input("nhap vao ten sach can tim kiem: ").lower()
            check=0
            for i in range(len(qls)):
                if(qls[i].tensach.lower()==tensach):
                    qls[i].hienthisach()
                    check=1
            if(check==0):
                    print("ten can tim kiem khong ton tai")      
        else:
            nhaxb=input("nhap vao nha xuat ban can tim kiem: ").lower()
            check=0
            for i in range(len(qls)):
                if(qls[i].nhaxb.lower()==nhaxb):
                    qls[i].hienthisach()
                    check=1
            if(check==0):
                    print("nha xuat ban can tim kiem khong ton tai")     
def main():
     
     while True:
        print()
        print("1.Nhap thong tin sach tu ban phim")
        print("2.Ghi va Doc quan ly sach tu file")
        print("3.Sua thong tin sach tu ma sach nhap vao")
        print("4.Them 1 cuon sach")
        print("5.Xoa  1 cuon sach")
        print("6.Tim kiem dua vao ma sach hoac ten sach hoac nha xuat ban")
        print("7.Thoat")
        while True:
         try:
          luachon=int(input("Moi ban nhap chuc nang(1-7): "))
          if(1<= luachon <=7):
             break
          else:
           print("chi nhap tu 1 den 7")          
         except:
            print("ban chi duoc nhap so nguyen")
        if(luachon==1):
              nhapthongtin()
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
            timkiem()
            input()   
        elif(luachon==7):
             os.system("cls")
             print("Xin chao va hen gap lai")
             break
main()                                          