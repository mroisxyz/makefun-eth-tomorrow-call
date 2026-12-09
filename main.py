import os

CALL = "ETH bleeds to $1,390: 0.0052% 8h funding keeps leveraged longs paying while $19.9B open interest dwarfs $10.3B daily volume, so every bounce is sold. Wrong on a close above $1,475."


def emit_call():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    stream = open(os.path.join(target, "entry.txt"), "w", encoding="utf-8")
    try:
        stream.write(CALL)
    finally:
        stream.close()


emit_call()
