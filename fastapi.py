from fastapi import FastAPI
import base64
import numpy as np

app = FastAPI()

@app.post("/")
async def process_audio(data: dict):
    audio_base64 = data["audio_base64"]

    # decode
    audio_bytes = base64.b64decode(audio_base64)

    # convert to numpy (simple assumption)
    arr = np.frombuffer(audio_bytes, dtype=np.int16)

    return {
        "rows": len(arr),
        "columns": ["audio"],
        "mean": {"audio": float(np.mean(arr))},
        "std": {"audio": float(np.std(arr))},
        "variance": {"audio": float(np.var(arr))},
        "min": {"audio": int(np.min(arr))},
        "max": {"audio": int(np.max(arr))},
        "median": {"audio": float(np.median(arr))},
        "mode": {"audio": int(np.bincount(arr).argmax()) if len(arr)>0 else 0},
        "range": {"audio": int(np.max(arr) - np.min(arr))},
        "allowed_values": {},
        "value_range": {"audio": [int(np.min(arr)), int(np.max(arr))]},
        "correlation": []
    }
