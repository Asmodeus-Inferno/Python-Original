thang=int(input("nhap vao thang: "))
nam=int(input("nhap vao nam: "))
if(thang>0 and thang<=12 ):
    if(thang==1 or thang==3 or thang==5 or thang==7 or thang==8 or thang==10 or thang==12):
        print("thang",thang,"co 31 ngay")
    if(thang==4 or thang==6 or thang==9 or thang==11):
        print("thang",thang,"co 30 ngay")
    if(thang==2):
        if((nam%4==0 and nam%100!=0) or (nam%400==0)):
            print("thang 2 co 29 ngay")
        else:
            print("thang 2 co 28 ngay")
else:
    print("khong co thang nay") 
import random
robot=random.randint(1,3)
user=int(input("Ban dinh ra cai gi ? : "))
if(robot==1):
    print("may ra keo")
if(robot==2):
    print("may ra bua")
if(robot==3):
    print("may ra bao")
if(user==1):
    print("nguoi choi ra keo")
if(user==2):
    print("nguoi choi ra bua")
if(user==3):
    print("nguoi choi ra bao") 
if(robot==1):
    if(user==2):
        print("nguoi choi thang")
    if(user==3):
        print("may thang")
    if(user==1):
        print("hue")
if(robot==2):
    if(user==1):
        print("may thang")
    if(user==3):
        print("nguoi choi thang")
    if(user==2):
        print("hue")        
if(robot==3):
    if(user==1):
        print("nguoi thang")
    if(user==2):
        print("may thang")
    if(user==3):
        print("hue")  


