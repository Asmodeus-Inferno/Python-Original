a=10
print("%o"%(a))
b=9
print("%o"%(b))
c=12.45563
print("%.2f"%(c))
d=" florentino  "
d1="**florentino**"
print(type(d))
print(d.capitalize()) #viết hoa chữ đâu tiên trong chuỗi
print(d.upper())
print(d.lower())
print(d.title())
print(d.strip())
print(d1.strip("*"))
print(len(d.strip()))
print(len(d))
print(d1.lstrip("*"))
s="hom nay troi mat vai"
s1="hom*nay*troi*mat*vai"
print(s.split(" ",-1))
# hoặc
# print(s.split())
print(s1.split("*",2))
s2="dau bung vai"
print(s2.count("dau"))
print(s2.count("dau",4,15))
