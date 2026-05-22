# Bai 1
price = int(input("Nhập đơn giá: "))
quantity = int(input("Nhập số lượng: "))

total = price * quantity

if total >= 1000000:
    discount = total * 0.1
    print("Được giảm khuyến mãi 10% : ", discount, "VND")
else: 
    total = price * quantity
    print("Số tiền cần được thanh toán là: ", total, "VND")

# Bai 2
count = 0
password = "123456"

while True:
    input_password = input("Nhập mật khẩu: ")

    if input_password == password:
        print("Đăng nhập thành công!")
        break
    else:
        count += 1
        print("Mật khẩu sai, vui lòng nhập lại")

        if count >= 3:
            print("Hết lần nhập")
            break