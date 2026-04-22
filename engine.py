from google import genai
from config import API_KEY, MODEL
from prompts import system_prompt

class ContentAIEngine:
    def __init__(self):
        self.client = genai.Client(api_key=API_KEY)

    def generate(self, user_input):
        prompt = system_prompt(user_input)
        response = self.client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text

    def viral_boost(self, content):
        prompt = f"""
أعد كتابة هذا المحتوى ليصبح أقوى وأكثر انتشارًا 10 مرات.
الشروط:
- Hook أقوى، مشاعر أكثر، جمل أقصر، فضول أعلى، إيقاع أسرع.
المحتوى:
{content}
"""
        response = self.client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text