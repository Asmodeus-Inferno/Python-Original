import os,sys
from math import *
os.system("cls")
class QLSV:
    def __init__(self,masv,tensv,lop,diemtoan,diemtin,diemtienganh):
        self.masv=masv
        self.tensv=tensv
        self.lop=lop
        self.diemtoan=diemtoan
        self.diemtin=diemtin
        self.diemtienganh=diemtienganh
    def output(self):
         print("Ma sinh vien:",self.masv)
         print("Ten sinh vien: ",self.tensv)
         print("Lop: ",self.lop)
         print("Diem toan: ",self.diemtoan)
         print("Diem tin: ",self.diemtin)
         print("Diem tieng anh: ",self.diemtienganh)

qlsv=[]

def hienthiDSSV():
    for i in range(len(qlsv)):
        qlsv[i].output()
def ghifile():
    with open("QLSV.txt","a") as file:
        for i in range(len(qlsv)):
            file.write(f"Sinh vien thu {i+1} :\n")
            file.write("Ma sinh vien: "+qlsv[i].masv + "\n")
            file.write("Ten sinh vien: "+qlsv[i].tensv + "\n")
            file.write("Lop: "+qlsv[i].lop + "\n")
            file.write("Diem toan: "+qlsv[i].diemtoan + "\n")
            file.write("Diem tin: "+qlsv[i].diemtin + "\n")
            file.write("Diem tieng anh: "+qlsv[i].diemtienganh + "\n")
        print("ghi file thanh cong")    
def docfile():
    with open("QLSV.txt","r") as file:
        for x in file.readlines():
            print(x,end="")
def nhapthongtinSV():
    n=int(input("nhap vao so luong sinh vien: "))
    for i in range(n):
        masv=input("Nhap vao ma sinh vien: ")
        tensv=input("Nhap vao ten sinh vien: ")
        lop=input("Nhap vao lop: ")
        diemtoan=input("Nhap diem toan: ")
        diemtin=input("Nhap diem tin: ")
        diemtienganh=input("Nhap diem tieng anh: ")
        SV=QLSV(masv,tensv,lop,diemtoan,diemtin,diemtienganh)
        qlsv.append(SV)
def suaSV():
    masvcansua=input("nhap vao ma sinh vien can sua: ")
    check=0
    for i in range(len(qlsv)):
        if(masvcansua==qlsv[i].masv):
            qlsv[i].tensv=input("Sua ten sinh vien: ")
            qlsv[i].lop=input("Sua lop: ")
            qlsv[i].diemtoan=input("Sua diem toan: ")
            qlsv[i].diemtin=input("Sua diem tin: ")
            qlsv[i].diemtienganh=input("Sua diem tieng anh: ")
            check=1
    if(check==1):        
     print("danh sach sau khi sua: ")
     hienthiDSSV()        
    elif(check==0):
        print("ma nay khong ton tai trong danh sach")        
            
def xoaSV():
        masvcanxoa=input("Nhap vao ma sinh vien can xoa: ")
        check=0
        for i in range(len(qlsv)):
            if(masvcanxoa==qlsv[i].masv):
                qlsv.remove(qlsv[i])
                check=1
        if(check==1):        
          print("danh sach sau khi xoa: ")
          hienthiDSSV()        
        else:
         print("ma nay khong ton tai trong danh sach")
def themSV():
        masv=input("Them vao ma sinh vien: ")
        tensv=input("Them vao ten sinh vien: ")
        lop=input("Them vao lop: ")
        diemtoan=input("Them diem toan: ")
        diemtin=input("Them diem tin: ")
        diemtienganh=input("Them diem tieng anh: ")
        SV=QLSV(masv,tensv,lop,diemtoan,diemtin,diemtienganh)
        qlsv.append(SV)  
        print("danh sach sau khi them: ")  
        hienthiDSSV()        

def main():
  while True:
     print("Bạn la ai ?")
     print("1.Sinh Vien")
     print("2.Giang vien")
     print("3.Ban giam hieu")
     print("4.Bo Giao Duc")
     print("5.Thoat")
     while True:
      try:
       choice=int(input("nhap vao lua chon: "))
       if(1<=choice<=5):
          break
       else:
          print("chi nhap tu 1 den 5")
      except:
       print("chi nhap so nguyen")
     if(choice==4):
      while True:
        print()
        print("1.Nhap thong tin sinh vien tu ban phim")
        print("2.Ghi thong tin quan ly sinh vien vao file")
        print("3.Doc thong tin quan ly sinh vien tu file")
        print("4.Sua thong tin sinh vien tu ma nhap vao")
        print("5.Them 1 sinh vien")
        print("6.Xoa  1 sinh vien")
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
            nhapthongtinSV()
            input()
        elif(luachon==2):
            ghifile()
            input()
        elif(luachon==3):
            docfile()
            input()
        elif(luachon==4):
            suaSV()
            input()
        elif(luachon==5):
            themSV()
            input()
        elif(luachon==6):
            xoaSV()
            input()   
        elif(luachon==7):
             os.system("cls")
             print("Xin chao va hen gap lai")
             break
     elif(choice==1):
      while True:
        print()
        print("3.Doc thong tin quan ly sinh vien tu file")
        print("7.Thoat")
        while True:
         try:
          luachon=int(input("Moi ban nhap chuc nang(3 va 7): "))
          if(luachon==3 or luachon==7):
             break
          else:
           print("chi nhap 3 va 7")          
         except:
            print("ban chi duoc nhap so nguyen")
        
        
        if(luachon==3):
           docfile()
           input()
        elif(luachon==7):
             os.system("cls")
             print("Xin chao va hen gap lai")
             break
     elif(choice==2):
      while True:
        print()
        print("2.Ghi thong tin quan ly sinh vien vao file")
        print("3.Doc thong tin quan ly sinh vien tu file")
        print("7.Thoat")
        while True:
         try:
          luachon=int(input("Moi ban nhap chuc nang(2,3,7): "))
          if(luachon==2 or luachon==3 or luachon==7):
             break
          else:
           print("chi nhap tu 2,3 va 7")          
         except:
            print("ban chi duoc nhap so nguyen")
        
        
        if(luachon==2):
            ghifile()
            input()
        elif(luachon==3):
           docfile()
           input()
        elif(luachon==7):
             os.system("cls")
             print("Xin chao va hen gap lai")
             break
     elif(choice==3):
      while True:
        print()
        print("1.Nhap thong tin sinh vien tu ban phim")
        print("2.Ghi thong tin quan ly sinh vien vao file")
        print("3.Doc thong tin quan ly sinh vien tu file")
        print("4.Sua thong tin sinh vien tu ma nhap vao")
        print("7.Thoat")
        while True:
         try:
          luachon=int(input("Moi ban nhap chuc nang(1,2,3,4,7): "))
          if(luachon==1 or luachon==2 or luachon==3 or luachon==4 or luachon==7):
             break
          else:
           print("chi nhap tu 1,2,3,4 va 7")          
         except:
            print("ban chi duoc nhap so nguyen")
        
        if(luachon==1):
            nhapthongtinSV()
            input()
        elif(luachon==2):
            ghifile()
            input()
        elif(luachon==3):
            docfile()
            input()
        elif(luachon==4):
            suaSV()
            input()
        elif(luachon==7):
             os.system("cls")
             print("Xin chao va hen gap lai")
             break    
     elif(choice==5):
            os.system("cls")
            print("EXIT")
            break
     else:
        print("vui long nhap lai:")
        continue
       
main()
                