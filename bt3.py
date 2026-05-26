raw_data = " eMP-001; nguyen van a ;0987654321;sale "\
            "| Emp-002; Tran Thi B; 0912-345-678 ; mkt  "\
            "| EMP-003 ; le van C ; 0988abc123 ; IT "

while True :
    print ("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print ("1. Hiển thị chuỗi dữ liệu gốc")
    print ("2. Chuẩn hóa dữ liệu và in báo cáo")
    print ("3. Tìm kiếm nhân viên theo mã ID")
    print ("4. Thoát chương trình")
    status = int(input("chọn case : "))

    match status : 
        case 1: 
            # Hiển thị dữ liệu gốc 
            print(raw_data)
            print("")
        case 2: 
            #Chuẩn hóa dữ liệu và in báo cáo
            lan = raw_data.split(";")

            ID = lan[0].upper()
            name = lan[1].title()
            room = lan[3].upper()
            number_user = lan[2].replace("-","")
            if number_user.isdigit ():
                if number_user > 6:
                    print("*" * 6 + number_user[6:])
            else : 
                print("Invalid Format")
            
            print(f"id:{ID}")
            print(f"Họ và tên :{name}")
            print(f"phòng bản:{room}")
            print(f"số điện thoại: {number_user}")
        case 3:
            #tìm kiếm  nhân viên theo mã ID
            search_id = input("nhập mã nhân viên : ")

            search_id = search_id.upper().strip()

            # tìm kiếm nhana viên 
            for search in 



