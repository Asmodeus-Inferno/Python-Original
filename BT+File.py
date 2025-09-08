# with open("sinhvien.txt","w") as file:
#     ma=input("Nhap ma: ") + "\n"
#     ten=input("Nhap ten: ") + "\n"
#     lop=input("Nhap lop: ") +"\n"
#     queQuan=input("Nhap que quan: ") + "\n"
#     file.writelines([ma, ten, lop, queQuan])
n=int(input("Nhap vao so luong sinh vien: "))
#nhap va luu danh sach vao file
for i in range(n):
 with open("sinhvien.txt","a") as file:
    ma=input("Nhap ma: ") + "\n"
    ten=input("Nhap ten: ") + "\n"
    lop=input("Nhap lop: ") +"\n"
    queQuan=input("Nhap que quan: ") + "\n"
    file.writelines([ma, ten, lop, queQuan])
#doc danh sach tu file
with open("sinhvien.txt") as file:
 for sv in file.readlines():
   print(sv,end="")