#mảng :)
#kiểu dữ liệu danh sách list
#trong 1 mảng có thể có nhiều kiểu dữ liệu(các nnlt khác chỉ có 1 kiểu)
#các cách khai báo
tb=[6,7,9,10,13,1.2]
print(type(tb))
print(tb)
a=[1,3.4,"Thanh"]
print(a)
a1=list([1,2,3,4,5])
print(a1[2])
print(a1[-3])
print(a1)
#danh sách(mảng) 2 chiều
a2=[[1,2,3],[4,5,6],[7,8,9],10]
print(a2)
#<ten_danh_sach>[start: end: step]
a3=[8,6,5,9,10,12]
print("vi tri: ",a3[1:6:2])
#<ten_DS_append()
a3.append(8)
a3.append(4)
print("append: ",a3)
#<ten_ds>insert(i, gtThem)
a4=[1,2,3,4,5,6,7]
a4.insert(7,10)#a4.insert(-1,10)
print("insert: ",a4)
#<ten_ds>.delitem_(<index>)
a5=[1,3,5,6,9]
a5.__delitem__(3) #mỗi bên 2 dấu gạch

print("delitem: ",a5)
#<ten_ds>.remove(<gt_can_xoa>) )(nó chỉ xóa phần tử đầu tiên)
a6=[1,2,3,4,3,5,6,7,8]
a6.remove(3) 
print("remove:",a6)
#nhập list từ bàn phím
b=[]

n=int(input("nhap so phan tu n: "))
for i in range(n):
    print("nhap phan tu thu",i,": ",end="")#end xóa kí tự xuống dòng
    x=int(input())
    b.append(x)
#print("mảng này là: ",b)
#2 cách:
for i in range(n):
 print("phần tử thứ",i,"là: ",b[i])
#for gt in b:
#  print("Gia tri phan tu cua mang: ",gt)
#  nhap vao n phan tu va tinh tong  
#sum(<ds>)
#len(<ds>)
#tong= sum(a)
#sorted(<ds>): tăng dần
#sorted(<ds>,reverse=True): giảm dần
c=[3,2,1,8,5,10,4]
print("độ dài mảng: ",len(c))
d=sorted(c)
print("sắp xếp theo tt tăng dần:",d)
e=sorted(c,reverse=True)
print("sắp xếp theo thứ tự giảm dần:",e)
print(max(c))
print(min(c))