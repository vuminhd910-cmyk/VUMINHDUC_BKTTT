total_wrong = 0 
while True: 
    password = int(input("Nhập mật khẩu: "))
    if total_wrong >=2 : 
        print("Tài khoản đã bị khóa")
        break 
    if password != 123456: 
        print("Mật khẩu sai vui lòng đăng nhập lại")
        total_wrong += 1 
        continue 
    else : 
       print("Đăng nhập thành công")  
    
