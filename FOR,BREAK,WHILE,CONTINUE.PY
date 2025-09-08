#for
#for<ten_bien> in <tap_hop>:
#    <lenh trong for>
s="Hello"
#for i in s:
#    print(i)
#end xuôi thì -1 ngược thì +1
for i in range(11,0,-1):  #chạy từ start đên end và nếu ko ghi step thì mặc định là 1  
    print(i)
n=int(input("nhap vao so n: "))
s=0
for i in range(1,n+1):
    s=s+i
print("tong la: ",s)

#while
#while(<dien_kien>):
#     <cac lenh trong while>
i1=1
while(i1<11):
    print(i1)
    i1+=2
n1=int(input("Nhap vao n1 : "))
i2=1
luythua=1
while(i2<=n1):
    luythua=luythua*i2
    i2+=1
print("luy thua: ",luythua)    

#break : gap thi thoat khoi vong lap(nhu c va thuong dat trong If)
s1=0
while(True):
    n3=int(input("nhap vao so duong:"))
    if(n3<0):
        break
    s1=s1+n3
print("tong (break) la: ",s1)
#continue : y nhu c
n4=int(input("nhao vao so bat ky:"))
s2=0
for i3 in range(1,n4+1,1):
    if(i3%2==1):
        continue
    s2=s2+i3
print("tong(continue) la: ",s2)
