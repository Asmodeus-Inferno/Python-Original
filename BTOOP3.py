import math
class PTB2:
    def __init__(self,a,b,c):
       self.a=a
       self.b=b
       self.c=c
    def tinhdelta(self):
       delta=(int(self.b)*int(self.b))-(4*int(self.a)*int(self.c))
       return delta
    def nghiem(self,delta):
        if(delta>0):
          x1=(-int(self.b)+math.sqrt(delta))/(2*int(self.a))
          x2=(-int(self.b)-math.sqrt(delta))/(2*int(self.a))
          print("nghiem x1: ",x1)
          print("nghiem x2: ",x2)
        elif(delta==0):
            x=-int(self.b)/(2*int(self.a))   
            print("nghiem x1=x2: ",x)
        else:
           print("phuong trinh vo nghiem")
    def luufile(self):           
       with open("PTB2.txt","a") as file:
          file.write("he so a: "+self.a + "\n")
          file.write("he so b: "+self.b + "\n")
          file.write("he so c: "+self.c + "\n")
          file.write("phuong trinh co dang: "+self.a+"x^2"+"+"+self.b+"x"+"+"+self.c + "\n")
          print("ghi file thanh cong")
    def docfile(self):
       with open("PTB2.txt","r") as file:
          for x in file.readlines():
             print(x,end="")
          

def main():
 while True:
   print()
   print("1.Nhap phuong trinh")
   print("2.Doc phuong trinh tu file")
   print("3.Nghiem")
   print("4.Luu phuong trinh")
   print("5.Thoat")
   

   luachon=int(input("nhap vao lua chon: "))
   if(luachon==1):
    a=input("nhap vao he so a: ")
    b=input("nhap vao he so b: ")
    c=input("nhap vao he so c: ")
    pt=PTB2(a,b,c)
    input()
   elif(luachon==2):
       pt.docfile()
       input()
   elif(luachon==3):
        pt.nghiem(pt.tinhdelta())
        input()
   elif(luachon==4):
        pt.luufile()
        input()
   elif(luachon==5):
        break
main()    

