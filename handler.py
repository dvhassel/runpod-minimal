import time
import runpod

# tmp
def handler(event):
    inp = event.get("input", None)
    return {
        "ok": True,
        "ts": time.time(),
        "input": inp,
    }

runpod.serverless.start({"handler": handler})