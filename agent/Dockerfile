FROM python:3.11-slim

WORKDIR /app

RUN pip install langgraph langchain-google-genai requests

COPY . .

# This container just stays alive to run tasks
CMD ["python", "agent.py"]
