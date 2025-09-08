a = 10
print("%o"%(a))
b=10.6543
print("%.2f"%(a))
c="hoc cong nghe "
print(c.capitalize())
d="hoc cong nghe "
print(d.upper())
e="HOC CONG NGHE"
print(e.lower())
f="hoc cong nghe"
print(f.title())
#strip xoa cach du thua o 2 dau va cuoi chuoi
h="  hoc cong nghe  "
print(h.strip())
print(len(h.strip()))
i="***hoc cong nghe***"
print(i.strip("*"))
print(i.lstrip("*"))
s="xin*chao*cac*ban"
print(s.split("*",2)) #-1 là tách hết
s1="toi muon dc noi chuyen voi linh"
print(s1.count("toi"))
print(s1.count("toi",4,11)) # xét từ kí tự thứ 4 đến kt thứ 11(trường hợp ko muốn xét hết)
print(s1.find("muon"))
print(s1.find("muon",0,4)) # xét từ kt 0 đến 4 (-1 là ko có)
x=["Golden","knight","Garo"]
y=" ".join(x)
print(y)
z1="len di clm tui m, khong choi thi nghi clm di"
print(z1.replace('clm','cc')) #thay all vị trí có chữ đó
print(z1.replace('clm','cc',1)) #thay 1 vị trí có chữ đó 


