import socket
import os

HOST = '127.0.0.1'
PORT = 1400

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("Server đang chạy...")

try:
    conn, addr = server_socket.accept()
    print(f"Kết nối từ: {addr}")
    
    # Nhận thông tin file
    data = conn.recv(1024).decode('utf-8')
    
    if data.startswith("FILE:"):
        file_name = data.split(":")[1]
        print(f"Client muốn gửi file: {file_name}")
        
        # Báo cho client biết server đã sẵn sàng
        conn.send("READY".encode('utf-8'))
        
        # Nhận nội dung file
        file_content = b""
        try:
            # Nhận dữ liệu cho đến khi client đóng kết nối
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                file_content += chunk
        except socket.timeout:
            pass  # Hết thời gian chờ nhận dữ liệu
        
        if file_content:
            try:
                # Giải mã nội dung file
                content_str = file_content.decode('utf-8')
                
                # Hiển thị nội dung file
                print(f"\n{'='*30} NỘI DUNG FILE {'='*30}")
                print(content_str)
                print(f"{'='*30} KẾT THÚC FILE {'='*30}\n")
                
                # Lưu file vào thư mục server
                save_path = f"received_{file_name}"
                with open(save_path, 'w', encoding='utf-8') as f:
                    f.write(content_str)
                
                file_size = os.path.getsize(save_path)
                print(f"Đã lưu file: {save_path} ({file_size} bytes)")
                
                # Gửi xác nhận cho client
                conn.send(f"Đã nhận file {file_name} thành công!".encode('utf-8'))
            except UnicodeDecodeError:
                print("Lỗi: Không thể giải mã file (có thể không phải file văn bản UTF-8)")
                conn.send("Lỗi: Không thể giải mã file!".encode('utf-8'))
        else:
            print("Lỗi: Không nhận được nội dung file")
            conn.send("Lỗi: Không nhận được nội dung file!".encode('utf-8'))
    else:
        print(f"Client gửi: {data}")
        conn.send("Server đã nhận tin nhắn!".encode('utf-8'))
    
    conn.close()
    print("Đã đóng kết nối với client")

except KeyboardInterrupt:
    print("\nServer đã được dừng thủ công.")
except Exception as e:
    print(f"Lỗi: {e}")

finally:
    server_socket.close()
    print("Server đã đóng")