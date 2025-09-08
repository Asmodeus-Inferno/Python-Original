class SinhVien:
  def __init__(self, hoTen, queQuan, lop, diemPython, diemTKWeb):
    self.hoTen=hoTen
    self.queQuan=queQuan
    self.lop=lop
    self.diemPython=diemPython
    self.diemTKWeb=diemTKWeb

  def tinhdiemtb(self):
   dtb = (self.diemPython*4+self.diemTKWeb*5)/9
   return round(dtb,2)
  def xeploai(self,dtb):
    if(0<=dtb<=11):  
      if(dtb<5):
       print("xếp loại yếu")
      elif(5<=dtb<7):
       print("xếp loại trung bình")
      elif(7<=dtb<8):
       print("xếp loại khá")    
      elif(8<=dtb<9):
       print("xếp loại giỏi")
      else:
       print("xếp loại xuất sắc")
    else:
      print("wrong")    
def tinhHocBong(dtb):
  if dtb>=8:
     print("Học bổng 3 triệu")
  else:
    print("không có học bổng")   
# dssv=[]

sv1=SinhVien("Tuan", "Ha Noi", "K19G1", 8, 9)
sv2=SinhVien("Minh","Thai Nguyen","K19G2",6,9)

# dssv.append(sv1)
# dssv.append(sv2)

print(sv2.hoTen,sv2.queQuan,sv2.lop,sv2.diemPython,sv2.diemTKWeb,sv2.tinhdiemtb())
print(type(sv1))
print(sv1.hoTen,sv1.queQuan,sv1.lop,sv1.diemPython,sv1.diemTKWeb,sv1.tinhdiemtb())
# print(dssv[0].hoTen)

#def bên trong class: methods
sv1.xeploai(sv1.tinhdiemtb())
sv2.xeploai(sv2.tinhdiemtb())

#def bên ngoài: hàm 
tinhHocBong(sv1.tinhdiemtb())
tinhHocBong(sv2.tinhdiemtb())