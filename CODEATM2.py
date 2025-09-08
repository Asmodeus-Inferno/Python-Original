while(True):
    print("-----ATM-----") 

    lsmenhgia = [500000, 200000, 100000, 50000, 20000, 5000,2000, 1000]
    n=int(input("Nhập vào số tiền bạn cần rút: "))
    
    soTo=0
    for i in range(len(lsmenhgia)):
     soTo=n//lsmenhgia[i]
     if(soTo>0):
        print(f"Mệnh giá {lsmenhgia[i]} : {soTo} tờ")
     n=n%lsmenhgia[i]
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