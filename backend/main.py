from fastapi import FastAPI, WebSocket, BackgroundTasks
import time

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Observability Engine Active"}

@app.websocket("/ws/stream")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Echo: {data}")

@app.post("/publish")
async def publish_event(data: dict):
    print(f"Received from Agent: {data}")
    await manager.broadcast
    return {"status": "sent"}



def run_agent():
    print("Agent started. Analyzing strategy...")

    while True:
        node_date = {"node": "Strategy_Analysis", "status": "processing", "value": 500}

        try:
            print(f"Current State: {node_date}")
        except Exception as e:
            print(f"Error: {e}")

        time.sleep(5)



if __name__ == "__main__":
    run_agent()
