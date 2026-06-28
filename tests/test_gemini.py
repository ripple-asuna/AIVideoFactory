from app.services.gemini_service import GeminiService

service = GeminiService()

result = service.analyze_video(
    "assets/raw/000001.mp4"
)

print(result)