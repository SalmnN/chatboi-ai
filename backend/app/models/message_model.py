from pydantic import BaseModel

# Model untuk pesan masuk dari frontend
class MessageRequest(BaseModel):
    message: str

# Model untuk balasan dari AI
class MessageResponse(BaseModel):
    reply: str
