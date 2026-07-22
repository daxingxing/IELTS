#!/usr/bin/env python3
"""生成听力练习音频（多角色 TTS 拼接为一个 mp3）。

用法：
    python3 scripts/generate_listening_audio.py --script daily/audio/day01.json --out daily/audio/day01.mp3

脚本 JSON 格式：
    {
      "voices": {"Dr. Hughes": "en-GB-ThomasNeural", "Emma": "en-GB-SoniaNeural", "Jack": "en-GB-RyanNeural"},
      "default_voice": "en-US-JennyNeural",
      "lines": [["Dr. Hughes", "Come in, Emma, Jack ..."], ["Emma", "Quite well, actually ..."]]
    }

依赖：pip install edge-tts；系统需安装 ffmpeg（用于拼接分段音频、插入停顿）。
在本环境的代理网络下，edge-tts 使用 certifi 自带证书，需先把代理 CA 追加进
certifi 的 cacert.pem，否则会报 SSL 证书校验失败——ensure_ca_trust() 会自动处理。
"""
import argparse
import asyncio
import json
import subprocess
import sys
import tempfile
from pathlib import Path

PROXY_CA_BUNDLE = Path("/root/.ccr/ca-bundle.crt")


def ensure_ca_trust():
    if not PROXY_CA_BUNDLE.exists():
        return
    try:
        import certifi
    except ImportError:
        return
    cacert_path = Path(certifi.where())
    marker = "ccr-agent-proxy"
    content = cacert_path.read_text()
    if marker in content:
        return
    bundle_text = PROXY_CA_BUNDLE.read_text()
    with cacert_path.open("a") as f:
        f.write(f"\n# {marker}\n")
        f.write(bundle_text)


async def synthesize_line(text, voice, out_path):
    import edge_tts

    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(str(out_path))


async def synthesize_all(lines, voices, default_voice, tmp_dir):
    segment_paths = []
    for i, (speaker, text) in enumerate(lines):
        voice = voices.get(speaker, default_voice)
        seg_path = tmp_dir / f"seg_{i:03d}.mp3"
        await synthesize_line(text, voice, seg_path)
        segment_paths.append(seg_path)
    return segment_paths


def concat_with_pauses(segment_paths, out_path, pause_ms=700):
    tmp_dir = segment_paths[0].parent
    silence_path = tmp_dir / "silence.mp3"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", str(pause_ms / 1000), "-q:a", "9", str(silence_path),
        ],
        check=True, capture_output=True,
    )

    concat_list = tmp_dir / "concat.txt"
    with concat_list.open("w") as f:
        for i, seg in enumerate(segment_paths):
            f.write(f"file '{seg.resolve()}'\n")
            if i != len(segment_paths) - 1:
                f.write(f"file '{silence_path.resolve()}'\n")

    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:a", "libmp3lame", "-q:a", "4", str(out_path),
        ],
        check=True, capture_output=True,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", required=True, help="对话脚本 JSON 文件路径")
    parser.add_argument("--out", required=True, help="输出 mp3 路径")
    args = parser.parse_args()

    ensure_ca_trust()

    script = json.loads(Path(args.script).read_text())
    voices = script.get("voices", {})
    default_voice = script.get("default_voice", "en-US-JennyNeural")
    lines = script["lines"]

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        segment_paths = asyncio.run(synthesize_all(lines, voices, default_voice, tmp_dir))
        concat_with_pauses(segment_paths, out_path)

    print(f"Generated: {out_path}")


if __name__ == "__main__":
    sys.exit(main())
