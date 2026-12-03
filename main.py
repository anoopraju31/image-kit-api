import uvicorn
from env import port

if __name__ == "__main__":
    uvicorn.run(app="src.app:app", host="0.0.0.0", port=port, reload=True)