
while(True):
 print("-----ATM-----")
 lsmenhgia={500000,200000,100000,50000,20000,5000,2000,1000}
 n=int(input("Nhập vào số tiền bạn cần rút: "))
 
 soTo=0
 for i in range(9):
    soTo=n//lsmenhgia
    print("Mệnh giá",lsmenhgia[i],":",soTo,"tờ")
    n=n%lsmenhgia[i]
#  a=n
#  to500k=a//500000
#  a=a-(to500k*500000)
#  to200k=a//200000
#  a=a-(to200k*200000)
#  to100k=a//100000
#  a=a-(to100k*100000)
#  to50k=a//50000
#  a=a-(to50k*50000)
#  to20k=a//20000
#  a=a-(to20k*20000)
#  to10k=a//10000
#  a=a-(to10k*10000)
#  to5k=a//5000
#  a=a-(to5k*5000)
#  to2k=a//2000
#  a=a-(to2k*2000)
#  to1k=a//1000
#  a=a-(to1k*1000)
#  to500=a//500
#  a=a-(to500*500)
#  to200=a//200
#  a=a-(to200*200)
#  to100=a//100
#  if(to500k>=1):
#   print("mệnh giá 500k: ",to500k,"tờ")
#  else:
#    pass
#  if(to200k>=1):
#   print("mệnh giá 200k: ",to500k,"tờ")
#  else:
#    pass
#  if(to100k>=1):
#   print("mệnh giá 100k: ",to100k,"tờ")
#  else:
#    pass
#  if(to50k>=1):
#   print("mệnh giá 50k: ",to50k,"tờ")
#  else:
#    pass
#  if(to20k>=1):
#   print("mệnh giá 20k: ",to20k,"tờ")
#  else:
#    pass
#  if(to10k>=1):
#   print("mệnh giá 10k: ",to10k,"tờ")
#  else:
#    pass
#  if(to5k>=1):
#   print("mệnh giá 5k: ",to5k,"tờ")
#  else:
#    pass
#  if(to2k>=1):
#   print("mệnh giá 2k: ",to2k,"tờ")
#  else:
#   pass
#  if(to1k>=1):
#   print("mệnh giá 1k: ",to1k,"tờ")
#  else:
#   pass
#  if(to500>=1):
#   print("mệnh giá 500: ",to500,"tờ")
#  else:
#   pass
#  if(to200>=1):
#   print("mệnh giá 200: ",to200,"tờ")
#  else:
#   pass
#  if(to100>=1):
#   print("mệnh giá 100: ",to100,"tờ")
#  else:
#   pass
 
 while(True):
  z=input("bạn muốn rút tiền tiếp ko: ")
  if((z!="YES" and z!='yes') and (z!="NO" and z!="no")):
   print("nhập lại")
   continue
  else:
   break
 if (z=="YES"or z=='yes'):
  continue
 elif(z=="NO"or z=='no'):
  print("Cảm Ơn Bạn Đã Sử Dụng Ngân Hàng Của Chúng Tôi")
  break
   
   
  
  
   
 
 

