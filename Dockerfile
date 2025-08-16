# Bước 1: Chọn một image nền tảng có sẵn Python
# python:3.11-slim là một phiên bản nhẹ, phù hợp cho deploy
FROM python:3.11-slim

# Bước 2: Cài đặt các phần mềm hệ thống cần thiết
# Ở đây chúng ta cần 'ffmpeg' để xử lý file âm thanh
RUN apt-get update && apt-get install -y ffmpeg

# Bước 3: Đặt thư mục làm việc bên trong container
# Mọi lệnh sau đó sẽ được thực thi trong thư mục /app này
WORKDIR /app

# Bước 4: Sao chép tệp requirements.txt vào container
COPY requirements.txt .

# Bước 5: Cài đặt các thư viện Python đã liệt kê
# --no-cache-dir giúp giảm kích thước của image cuối cùng
RUN pip install --no-cache-dir -r requirements.txt

# Bước 6: Sao chép toàn bộ mã nguồn và các tệp khác vào container
# Dấu "." đầu tiên đại diện cho thư mục hiện tại trên máy bạn
# Dấu "." thứ hai đại diện cho thư mục làm việc hiện tại trong container (/app)
COPY . .

#Mở cổng 7860 để có thể truy cập từ bên ngoài
EXPOSE 7860

# Bước 7: Lệnh mặc định sẽ được chạy khi container khởi động
CMD ["python", "app.py"]