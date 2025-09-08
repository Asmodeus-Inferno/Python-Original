class Rectangle:
    def __init__(self,chieudai,chieurong):
       self.chieudai=chieudai
       self.chieurong=chieurong
    def dientichhinhchunhat(self):
        s=int(self.chieudai)*int(self.chieurong)
        print("dien tich hinh chu nhat la: ",s)
    def chuvihinhchunhat(self):
        cv=(int(self.chieudai)+int(self.chieurong))*2
        print("chu vi hinh chu nhat: ",cv)
    def ghivaofile(self):
     with open("hcn.txt","a") as file:
      file.write("chieu dai:"+ self.chieudai + "\n")
      file.write("chieu rong:"+ self.chieurong + "\n")
      print("ghi file thanh cong")
    def docfile(self):
       with open("hcn.txt","r") as file:
          for x in file.readlines():
             print(x,end="")
             
def main():
 while True:
   print()
   print("1.Nhap hinh chu nhat")
   print("2.Doc chieu dai va chieu rong")
   print("3.Chu vi")
   print("4.Dien tich")
   print("5.Luu hinh chu nhat vao file")
   print("6.Thoat")

   luachon=int(input("nhap vao lua chon: "))
   if(luachon==1):
    chieudai=input("nhap vao chieu dai: ")
    chieurong=input("nhap vao chieu rong: ")
    hcn=Rectangle(chieudai,chieurong)
    input()
   elif(luachon==2):
       hcn.docfile()
       input()
   elif(luachon==3):
        hcn.chuvihinhchunhat()
        input()
   elif(luachon==4):
        hcn.dientichhinhchunhat()
        input()
   elif(luachon==5):
        hcn.ghivaofile()
        input()
   elif(luachon==6):
        break
main()    