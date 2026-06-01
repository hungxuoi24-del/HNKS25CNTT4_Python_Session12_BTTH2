saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

choice = 0

while choice != 7:
    print()
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn (1-7): "))

    match choice:
        # CHỨC NĂNG 1:
        case 1:
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm đang trống!")
            else:
                print("\nDanh sách sổ tiết kiệm")
                for index, customer in enumerate(saving_accounts, start = 1):
                    account_id = customer["account_id"]
                    customer_name = customer["customer_name"]
                    balance = customer["balance"]
                    term_month = customer["term_months"]
                    interest_rate = customer["interest_rate"]
                    status = customer["status"]

                    print(f"{index}. Mã sổ: {account_id} | Khách hàng: {customer_name} | Số tiền gửi: {balance} | Kỳ hạn: {term_month} tháng | Lãi suất: {interest_rate}%/năm | Trạng thái: {status}")

        # CHỨC NĂNG 2:
        case 2:
            # mã sổ tiết kiệm
            while True:
                account_id = input("\nNhập mã sổ tiết kiệm: ").strip().upper()
                if not account_id:
                    print("Mã sổ tiết kiệm không được để trống!")
                    continue
                
                for customer in saving_accounts:
                    if account_id == customer["account_id"]:
                        print("Mã sổ tiết kiệm trùng! Vui lòng nhập lại")
                        break
                else:
                    break
            
            # tên khách hàng
            while True: 
                customer_name = input("Nhạp tên khách hàng: ").title().strip()
                if not customer_name:
                    print("Tên khách hàng không được để trống!")
                else: 
                    break
            
            # số tiền gửi
            while True:
                balance = (input("Nhập số tiền gửi: ")).strip()
                if not balance.isdigit() or int(balance) <= 0:
                    print("Số tiền gửi không hợp lệ!")
                else:
                    balance = int(balance)
                    break
            
            # kỳ hạn
            while True:
                term_month = input("Nhập số kỳ hạn gửi theo tháng: ").strip()
                if not term_month.isdigit() or int(term_month) <= 0:
                    print("Kỳ hạn gửi theo tháng không hợp lệ!")
                else:
                    term_month = int(term_month)
                    break
            
            # lãi suất
            while True:
                interest_rate = float(input("Nhập lãi suất năm: "))
                if not interest_rate or interest_rate <= 0:
                    print("Lãi suất năm không không hợp lệ!")
                else:
                    break
            
            new_saving_book = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_month,
                "interest_rate": interest_rate,
                "status": "active"
            }

            saving_accounts.append(new_saving_book)

        # CHỨC NĂNG 3:    
        case 3:
            while True:
                account_id = input("\nNhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
                if not account_id:
                    print("Mã sổ tiết kiệm không được để trống!")
                else:
                    break

            for customer in saving_accounts:
                if account_id == customer["account_id"]:
                    # Kiểm tra trạng thái tất toán 
                    if customer["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break

                    # Nếu mã sổ có trong danh sách thì bắt đầu cập nhật
                    # tên khách hàng
                    while True:
                        customer_name = input("Cập nhật tên khách hàng mới: ").strip().title()
                        if not customer_name:
                            print("Tên khách hàng không được để trống!")
                        else:
                            break
                    
                    # số tiền gửi
                    while True:
                        balance = (input("Nhập số tiền gửi: ")).strip()
                        if not balance.isdigit() or int(balance) <= 0:
                            print("Số tiền gửi không hợp lệ!")
                        else:
                            balance = int(balance)
                            break
                    
                    # kỳ hạn
                    while True:
                        term_month = input("Nhập số kỳ hạn gửi theo tháng: ").strip()
                        if not term_month.isdigit() or int(term_month) <= 0:
                            print("Kỳ hạn gửi theo tháng không hợp lệ!")
                        else:
                            term_month = int(term_month)
                            break
                    
                    # lãi suất
                    while True:
                        interest_rate = float(input("Nhập lãi suất năm: "))
                        if not interest_rate or interest_rate <= 0:
                            print("Lãi suất năm không không hợp lệ!")
                        else:
                            break
                    
                    customer["customer_name"] = customer_name
                    customer["balance"] = balance
                    customer["term_months"] = term_month
                    customer["interest_rate"] = interest_rate
                    print("Cập nhật thông tin sổ tiết kiệm thành công")
                    
            # Nếu duyệt qua hết mà không tìm thấy sẽ chạy lệnh else
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")

        # CHỨC NĂNG 4:
        case 4:
            while True:
                account_id = input("\nNhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
                if not account_id:
                    print("Mã sổ tiết kiệm không được để trống!")
                else:
                    break
            
            for customer in saving_accounts:
                if account_id == customer["account_id"]:

                    if customer["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        customer["status"] = "closed"
                        print("Tất toán sổ tiết kiệm thành công")
                        break
            else:
                print("Không tìm thấy sổ tiết kiểm cần tất toán!")

        # CHỨC NĂNG 5:
        case 5:
            while True:
                account_id = input("\nNhập mã sổ tiết kiệm: ").strip().upper()
                if not account_id:
                    print("Mã sổ tiết kiệm không được để trống!")
                else:
                    break
            
            for customer in saving_accounts:
                if account_id == customer["account_id"]:
                    if customer["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        balance = customer["balance"]                # tiền gửi
                        interest_rate = customer["interest_rate"]    # Lãi suất năm
                        term_month = customer["term_months"]         # Kỳ hạn

                        # Tiền lãi
                        interest = balance * interest_rate / 100 * term_month / 12
                        # Tổng tiền
                        total_money = balance + interest

                        print(f"Số tiền lãi là : {interest:,}VNĐ")
                        print(f"Tổng tiền dự kiến khi đến hạn: {total_money:,}VNĐ")
                    break
            # Duyệt hết vòng for nếu thấy thì break còn ko tìm thấy sẽ chạy xuống else    
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")

        # CHỨC NĂNG 6:
        case 6:
            while True:
                account_id = input("\nNhập mã sổ tiết kiệm: ").strip().upper()
                if not account_id:
                    print("Mã sổ tiết kiệm không được để trống!")
                else:
                    break
            
            for customer in saving_accounts:
                if account_id == customer["account_id"]:
                    if customer["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        months_input = int(input("Nhập số tháng thực gửi: "))
                        if not months_input or months_input <= 0:
                            print("Số tháng thực gửi không hợp lệ!")
                        else:
                            balance = customer["balance"]               # tiền gửi
                            interest_rate = customer["interest_rate"]   # lãi suất năm
                            term_month = customer["term_months"]        # Kỳ hạn


                            # tính tiền lãi được áp dụng
                            if months_input < term_month:                  
                                applied_rate = 0.5
                                print("Khách hàng rút trước hạn")
                            else:
                                applied_rate = interest_rate
                                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                                actual_interest = balance * applied_rate / 100 * months_input / 12
                                total_profit = balance + applied_rate

                                print(f"Lãi suất được áp dụng: {applied_rate}")
                                print(f"Tổng lãi thực nhận: {actual_interest:,}VNĐ")
                                print(f"Tổng tiền thực nhận: {total_profit:,}VNĐ")
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")

        # CHỨC NĂNG 7:    
        case 7:
            print("Thoát chương trình.")
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại")