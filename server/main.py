from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

# Load AI text generation model
generator = pipeline('text-generation', model='gpt2')

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
async def root():
    return {"message": "AI Platform is running!"}

@app.post("/generate")
async def generate_text(request: PromptRequest):
    result = generator(request.prompt, max_length=50, num_return_sequences=1)
    return {"response": result[0]['generated_text']}
