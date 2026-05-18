import random

name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
yob = input("Nhập năm sinh: ")
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
cost = float(input("Nhập chi phí khám: "))
random_number = random.randint(100, 999)

print("---Thẻ bệnh nhân---")
print(f"Mã BN       :BN{yob}{random_number}")
print(f"Tên         :{name}")
print(f"gender      :{gender}")
print(f"Điện thoại  :{phone}")
print(f"Email       :{email}")
print(f"Triệu chứng :{symptom}")
print(f"Chi phí     :{cost}")