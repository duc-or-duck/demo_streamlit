import socket
import os

HOST = '127.0.0.1'
PORT = 1400

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    
    # Nhập đường dẫn file
    file_path = input("Nhập đường dẫn file .txt: ")
    
    # Kiểm tra file tồn tại
    if not os.path.exists(file_path):
        print("File không tồn tại!")
        client_socket.close()
        exit()
    
    # Gửi tên file trước
    file_name = os.path.basename(file_path)
    client_socket.send(f"FILE:{file_name}".encode('utf-8'))
    
    # Đợi phản hồi từ server
    response = client_socket.recv(1024).decode('utf-8')
    if response == "READY":
        # Gửi nội dung file
        with open(file_path, 'r', encoding='utf-8') as file:
            file_content = file.read()
            client_socket.sendall(file_content.encode('utf-8'))
        
        # Nhận xác nhận từ server
        confirmation = client_socket.recv(1024).decode('utf-8')
        print(f"Server: {confirmation}")
    
except ConnectionResetError:
    print("Server đã đóng kết nối!")
except Exception as e:
    print(f"Lỗi: {e}")

finally:
    client_socket.close()