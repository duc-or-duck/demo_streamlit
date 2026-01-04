# import socket
# import os

# HOST = '127.0.0.1'
# PORT = 1400

# def get_valid_file_path():
#     """Hàm lấy đường dẫn file hợp lệ"""
#     while True:
#         file_path = input("Nhập đường dẫn file .txt: ").strip()
        
#         # Xóa dấu ngoặc kép nếu có
#         file_path = file_path.strip('"').strip("'")
        
#         if not file_path:
#             print("Vui lòng nhập đường dẫn!")
#             continue
            
#         # Kiểm tra file tồn tại
#         if not os.path.exists(file_path):
#             print(f"File không tồn tại! Đường dẫn: {file_path}")
#             print("Vui lòng thử lại.")
#             continue
            
#         # Kiểm tra có phải file không
#         if not os.path.isfile(file_path):
#             print(f"Đây không phải là file! Đường dẫn: {file_path}")
#             print("Vui lòng thử lại.")
#             continue
            
#         # Kiểm tra định dạng file (tùy chọn)
#         if not file_path.lower().endswith('.txt'):
#             print("Cảnh báo: File không có đuôi .txt. Tiếp tục? (y/n): ", end='')
#             if input().lower() != 'y':
#                 continue
                
#         return file_path

# def send_file(client_socket, file_path):
#     """Hàm gửi file lên server"""
#     try:
#         # Đọc nội dung file
#         with open(file_path, 'r', encoding='utf-8') as file:
#             file_content = file.read()
        
#         # Gửi tên file trước
#         file_name = os.path.basename(file_path)
#         print(f"Đang gửi file: {file_name}")
#         client_socket.send(f"FILE:{file_name}".encode('utf-8'))
        
#         # Đợi phản hồi từ server
#         response = client_socket.recv(1024).decode('utf-8')
#         if response == "READY":
#             # Gửi nội dung file
#             client_socket.sendall(file_content.encode('utf-8'))
#             print(f"Đã gửi {len(file_content)} ký tự")
            
#             # Đánh dấu kết thúc gửi dữ liệu (tùy chọn)
#             # Trong mô hình này, server sẽ nhận cho đến khi không còn dữ liệu
            
#             # Nhận xác nhận từ server
#             confirmation = client_socket.recv(1024).decode('utf-8')
#             print(f"\nPhản hồi từ server: {confirmation}")
#             return True
#         else:
#             print(f"Server không sẵn sàng. Phản hồi: {response}")
#             return False
            
#     except UnicodeDecodeError:
#         print("Lỗi: Không thể đọc file với encoding UTF-8")
#         return False
#     except Exception as e:
#         print(f"Lỗi khi gửi file: {e}")
#         return False

# def main():
#     try:
#         # Kết nối đến server
#         print(f"Đang kết nối đến {HOST}:{PORT}...")
#         client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         client_socket.settimeout(10)  # Timeout 10 giây
#         client_socket.connect((HOST, PORT))
#         print("Kết nối thành công!")
        
#         # Lấy đường dẫn file
#         file_path = get_valid_file_path()
        
#         # Gửi file
#         if send_file(client_socket, file_path):
#             print("Gửi file thành công!")
#         else:
#             print("Gửi file thất bại!")
            
#     except ConnectionRefusedError:
#         print("Không thể kết nối đến server. Hãy chắc chắn server đang chạy!")
#     except socket.timeout:
#         print("Kết nối timeout!")
#     except ConnectionResetError:
#         print("Server đã đóng kết nối!")
#     except Exception as e:
#         print(f"Lỗi không xác định: {e}")
        
#     finally:
#         # Đảm bảo đóng socket
#         try:
#             client_socket.close()
#             print("Đã đóng kết nối")
#         except:
#             pass

# if __name__ == "__main__":
#     main()


from flask import Flask, request
import pandas as pd
import traceback
_name_ = ""
app = Flask(_name_)
df = pd.read_csv("../buoi_2/file/Telco-Customer-Churn.csv")
@app.route("/phoneService_count")
def username_count():
    result = df['PhoneService'].to_json() 
    return result


@app.route("/get_customer_info")
def getCusInfo():
    customerID = request.args.get('customerID')
    result = df[df['customerID'] == customerID].to_json()
    return result
if __name__ == "__main__":
    app.run()