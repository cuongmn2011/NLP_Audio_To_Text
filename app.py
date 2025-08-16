# app.py

import gradio as gr
from transcriber import SpeechToTextConverter

# --- 1. Khởi tạo mô hình MỘT LẦN DUY NHẤT ---
# Việc này đảm bảo mô hình chỉ được tải vào bộ nhớ một lần khi ứng dụng khởi động.
print("Starting the web application and loading the model...")
converter = SpeechToTextConverter()

# --- 2. Định nghĩa hàm xử lý cho giao diện ---
# Hàm này sẽ được Gradio gọi mỗi khi người dùng tải lên một file.
def speech_to_text_interface(audio_file):
    # Gọi phương thức transcribe từ đối tượng converter đã được khởi tạo
    return converter.transcribe(audio_file)

# --- 3. Tạo giao diện Gradio ---
iface = gr.Interface(
    fn=speech_to_text_interface,
    inputs=gr.Audio(type="filepath", label="Tải lên file âm thanh (.wav, .mp3)"),
    outputs=gr.Textbox(label="Kết quả chuyển đổi"),
    title="🎙️ Đò án nhóm 7:Chuyển đổi Giọng nói thành Văn bản",
    description="""
    Tải lên một file âm thanh tiếng Việt để xem kết quả được chuyển đổi bởi mô hình PhoWhisper-large.

    **Thành viên nhóm:**
    - Nguyễn Mạnh Cường
    - Nguyễn Thanh Kỳ
    - Đặng Thiên Phước
    - Phạm Văn Cường
    """,allow_flagging="never",
    examples=[["VIVOSSPK01_R175.wav"]]
)

# --- 4. Khởi chạy ứng dụng web ---
# server_name="0.0.0.0" cho phép truy cập từ bên ngoài container.
# server_port=7860 là cổng mặc định của Gradio.
print("Launching Gradio interface... Access it at http://localhost:7860")
iface.launch(server_name="0.0.0.0", server_port=7860)