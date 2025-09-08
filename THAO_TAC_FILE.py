#type: string
#mở file
file=open("sinhvien.txt",'w',encoding='utf-8')
#do file này nằm cùng đường dẫn,nếu khác đường dẫn thì thay vì điền tên file,ta sẽ điền đường dẫn
#Ghi dữ liệu vào tệp(mở tệp ở chế độ ghi(w,a))
# file.write("\nngủ đi")
# file.write("\nnói nhiều quá")
s=["Kênh Học CN\n","Là kênh dạy lập trình miễn phí\n","ĐK và chia sẻ"]
file.writelines(s)
file.close()
#đọc dữ liệu từ tệp
file=open("sinhvien.txt","r",encoding="utf-8")
# s = file.read() # có thể có tham số

# s=file.readline()
# s1=file.readline()
# s2=file.readline()
# print(s,end="")
# print(s1,end="")
# print(s2)

# s=file.readlines()
# print(s)
file.close()
#mở file c2 và thao tác file trực tiếp
with open ("sinhvien.txt") as file:
    s=file.read()
    print(s)
#lệnh này không cần sài close để đóng 