
# def tinhtiendien(a):
#     tiendien=0
#     tongtien=0
#     if(a<=100):
#         tiendien=a*1500
#     elif(a>100 and a<=200):
#         tiendien=100*1500+(a-100)*2000
#     elif(a>200 and a<=300):
#         tiendien=100*1500+100*2000+(a-200)*2500
#     elif(a>300):
#         tiendien=100*1500+100*2000+100*2500+(a-300)*3000   
#     vat=tiendien*0.1
#     tongtien=tiendien+vat
#     return int(tongtien)

# n=int(input("nhập vào số lượng hộ dùng điện: "))
# for i in range(n):
#     with open("data.txt","a") as file:
#         while True:
#          maho=input("nhập mã hộ: ") + "\n"
#          if(len(maho.strip())==0):
#              continue
#          else:
#               break 
#         while True:
#          tenchuho=input("nhập tên chủ hộ: ") + "\n"
#          if(len(tenchuho.strip())==0):
#              continue
#          else:
#              break
#         while True:
#             diachi=input("nhập vào địa chỉ: ") + "\n"
#             if(len(diachi.strip())==0):
#                continue
#             else:
#                 break
#         while True:
#             sokw=int(input("nhập vào số KW: "))
#             if(sokw<0):
#                 continue
#             else:
#                 break
#         tongtien=tinhtiendien(sokw) 
#         sokw=str(sokw) + "\n"
#         tongtien=str(tongtien) + "\n"
#         file.writelines([maho, tenchuho, diachi, sokw,tongtien])   

print("\t".join(["Ma ho","Ten ho","Dia chi","So KW","Tong tien dien"]))
cont=0
with open("data.txt","r") as file:
  for gd in file.readlines():
        print(gd.replace("\n","")+"\t",end="")
        cont+=1
        if(cont%5==0):
            print()
        