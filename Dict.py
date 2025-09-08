#Khai bao bien kieu tu dien
thongtinSV={
    "MaSV": 1,
    "TenSV":"Phan Bao Tin",
    "QueQuan": "Ha Noi",
    "ChuyenNganh" : "CNTT"
}
thongtinSV1={
    "MaSV": 2,
    "TenSV":"ZURA",
    "QueQuan":"EDO",
    "Chuyen Nganh": "Co Khi",
}
print(thongtinSV)
#<ten_bien>[<key>]
print("in theo key(chuyen nganh): ",thongtinSV["ChuyenNganh"]," và ",thongtinSV1["Chuyen Nganh"])
#<ten_bien>.get(<key>)
print("in ra mã theo get:",thongtinSV.get("MaSV"),"va",thongtinSV1.get("MaSV"))
#<ten_bien>.value()
print(thongtinSV.values())
#Duyet qua tat ca cac phan tu trong kieu tu dien 
for i in thongtinSV:
    print(i, ":", thongtinSV[i])
# nhap du lieu cho kieu tu dien
thongtinSV2={}
n=int(input("nhap n :"))

for i in range(n):
    keys=input()
    values=input()
    thongtinSV2[keys]=values
print(thongtinSV2)
#<ten_bien>.clear()
thongtinSV1.clear()
print("thử clear với thongtinSV1: ",thongtinSV1)
#<ten_bien>.__delitem__(<key>)
thongtinSV.__delitem__("QueQuan")
print("thử xóa quê quán bằng delitem trên thongtinSV: ",thongtinSV)