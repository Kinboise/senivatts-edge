import asyncio
import edge_tts
import os

VOICE = "zh-CN-YunyangNeural"
RATE  = "+0%"          # 语速，可写 "+10%" "-20%" 等

async def _save(text, filename):
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
    await communicate.save(filename)

def hantts(line: str, savename: str):
    os.makedirs(os.path.dirname(savename) or ".", exist_ok=True)
    asyncio.run(_save(line, savename))

def hanlinetts(file: str):
    os.makedirs("wav", exist_ok=True)
    with open(file, encoding="utf-8") as f:
        lines = [x.strip() for x in f if x.strip()]
    for i, line in enumerate(lines):
        hantts(line, f"wav/{i}.wav")

if __name__ == "__main__":
    hanlinetts("lx.txt")