s="hello cac ban den voi\n\t PARALLEL WORLD" #xuống nhiều dòng thì sử dụng liên tiếp \n\n\n... tương tụ \t
print(s)
s1="cc"
s2="hihi link"
s3=s1+s2
print(s3)
print(s3*3) #nhân với 0 với số âm ra chuỗi rỗng
s4='i'in s3
print(s4)
s5='v' in s3
print(s5)
print(s3[7])
print(s3[-1])
s6="ua"+s2[4:9]
print(s6)
a=10
b=20
c=30.3
d="hi e"
print("gia tri cua a la %d va b la %d va c la %f va d la %s "% (a,b,c,d))
print("gia tri cua a la {0} va b la {1} va c la {2} va d la {3} ".format (a,b,c,d))