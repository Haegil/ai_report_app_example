from dotenv import load_dotenv
import os

# .env 파일을 읽어 환경변수로 등록한다.
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
  print("API KEY가 정상적으로 불러와졌습니다.")
  print(api_key[:10] + "*" * 20)
else:
  print("OPENAI_API_KEY가 설정되지 않았습니다.")