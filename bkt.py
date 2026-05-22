price = float(input("Đơn giá của sản phẩm: "))
quantity = int(input("Số lượng mua: "))

total_price = price * quantity 
if total_price >= 1000000 : 
    total_price = total_price * 0.9 
elif total_price < 1000000: 
    total_price = total_price 

print("Số tiền cuối cùng khách phải thanh toán", total_price) 