import uvicorn
import os
from dotenv import load_dotenv  # Add this line

load_dotenv()  # ini wajib sebelum pakai os.getenv()
print("API Key:", os.getenv("OPENAI_API_KEY"))

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=5000, reload=True)