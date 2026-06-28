import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


class GeminiService:

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY 未配置")

        self.client = genai.Client(api_key=api_key)

        self.model = "gemini-2.5-flash"

        with open("config/prompt.txt", "r", encoding="utf-8") as f:
            self.prompt = f.read()

    def analyze_video(self, video_path):

        print(f"上传视频：{video_path}")

        uploaded_file = self.client.files.upload(
            file=video_path
        )

        print("等待Gemini处理视频...")

        response = self.client.models.generate_content(
            model=self.model,
            contents=[
                uploaded_file,
                self.prompt
            ],
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json"
            )
        )

        return json.loads(response.text)