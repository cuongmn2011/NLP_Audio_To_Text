Chắc chắn rồi Cường. Dưới đây là toàn bộ nội dung đã được định dạng lại bằng Markdown, bạn chỉ cần sao chép và dán vào file `README.md` là được.

-----

\<br\>

# 🎙️ Ứng dụng Web Chuyển đổi Giọng nói thành Văn bản

Đây là một ứng dụng web đơn giản, được xây dựng bằng **Python** và **Gradio**, cho phép người dùng tải lên file âm thanh và nhận lại văn bản tiếng Việt tương ứng. Lõi xử lý của ứng dụng sử dụng mô hình AI `vinai/PhoWhisper-large`. Toàn bộ ứng dụng được đóng gói trong một môi trường **Docker** để có thể chạy ở bất cứ đâu.

-----

## 📋 Yêu cầu Cài đặt

Trước khi bắt đầu, bạn cần đảm bảo đã cài đặt các phần mềm sau trên máy tính:

  * **[Docker Desktop](https://www.docker.com/products/docker-desktop/)**: Công cụ để xây dựng và chạy các ứng dụng container hóa.
  * **Internet**: Cần có kết nối mạng ổn định cho lần chạy đầu tiên để tải mô hình AI (dung lượng khoảng 3GB).

-----

## 📂 Cấu trúc dự án

Dự án được tổ chức với cấu trúc module hóa để dễ dàng bảo trì và mở rộng:

```
speech_to_text_web_app/
│
├── transcriber.py       # Lõi xử lý mô hình AI, tách biệt logic
├── app.py               # Ứng dụng web Gradio, xử lý giao diện
├── requirements.txt     # Các thư viện Python cần thiết
├── Dockerfile           # Công thức để build Docker image
└── README.md            # File hướng dẫn này
```

-----

## 🚀 Hướng dẫn chạy ứng dụng

Làm theo các bước sau để khởi chạy giao diện web.

### **Bước 1: Build Docker Image**

Mở terminal (Command Prompt hoặc PowerShell) trong thư mục gốc của dự án. Chạy lệnh sau để xây dựng môi trường cho ứng dụng web của bạn.

> Lệnh này sẽ đọc `Dockerfile`, cài đặt Python, FFmpeg, Gradio và các thư viện cần thiết khác vào một "image" tên là `speech-web-app`.

> ```bash
> docker build -t speech-web-app .
> ```

### **Bước 2: Chạy ứng dụng Web**

Sau khi build xong, chạy lệnh dưới đây để khởi động container. Lệnh này sẽ chạy ứng dụng web và mở một cổng để bạn có thể truy cập từ trình duyệt.

> ```bash
> docker run -it --rm -p 7860:7860 -v huggingface_cache:/root/.cache/huggingface speech-web-app
> ```
>
> **Giải thích lệnh:**
>
>   * `-p 7860:7860`: Mở cổng `7860` từ container ra máy tính của bạn để truy cập giao diện web.
>   * `-v huggingface_cache:/root/.cache/huggingface`: Sử dụng volume để lưu cache của mô hình, giúp bạn chỉ cần tải mô hình một lần duy nhất.
>   * `--rm`: Tự động xóa container sau khi bạn dừng nó (bằng `Ctrl + C`).
>   * `-it`: Chạy ở chế độ tương tác để bạn có thể xem log trực tiếp.

### **Bước 3: Truy cập và sử dụng ứng dụng**

1.  Sau khi chạy lệnh ở Bước 2, hãy đợi trong terminal cho đến khi bạn thấy các dòng log khởi tạo mô hình và chạy giao diện.
2.  Mở trình duyệt web (Chrome, Firefox,...) và truy cập vào địa chỉ:
    > **http://localhost:7860**
3.  Giao diện web sẽ hiện ra. Giờ bạn có thể kéo thả hoặc nhấn vào ô "Tải lên file âm thanh" để chọn file từ máy tính và xem kết quả trực tiếp trên trình duyệt.

Chúc bạn thành công\!