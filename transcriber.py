# transcriber.py

import torch
from transformers import pipeline
import time

class SpeechToTextConverter:
    """
    Lớp base để xử lý việc chuyển đổi giọng nói thành văn bản.
    Mô hình sẽ được khởi tạo một lần và tái sử dụng.
    """
    def __init__(self, model_name="vinai/PhoWhisper-large"):
        """
        Khởi tạo và tải mô hình vào bộ nhớ.
        """
        print("--- MODEL INITIALIZATION ---")
        start_time = time.time()
        
        # Tự động chọn GPU nếu có, ngược lại dùng CPU
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        print(f"Initializing model '{model_name}' on device: {device}")
        
        # Khởi tạo pipeline
        self.transcriber = pipeline(
            "automatic-speech-recognition", model=model_name, device=device
        )
        
        end_time = time.time()
        print(f"Model initialized in {end_time - start_time:.2f} seconds.")
        print("-----------------------------")

    def transcribe(self, audio_filepath):
        """
        Hàm chính để chuyển đổi một file âm thanh thành văn bản.

        Args:
            audio_filepath (str): Đường dẫn đến file âm thanh tạm thời do Gradio cung cấp.

        Returns:
            str: Văn bản đã được chuyển đổi.
        """
        if audio_filepath is None:
            return "Vui lòng tải lên một file âm thanh."
            
        print(f"Processing audio file: {audio_filepath}")
        start_time = time.time()
        
        # Thực hiện chuyển đổi
        text = self.transcriber(audio_filepath)["text"]
        
        end_time = time.time()
        print(f"Transcription complete in {end_time - start_time:.2f} seconds.")
        return text