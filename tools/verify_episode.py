"""Verify a local episode's bytes and media; no upload or API calls."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def verify(root):
    root = Path(root).resolve()
    manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
    for item in manifest['files']:
        path = (root / item['path']).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f'Missing or unsafe path: {item["path"]}')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != item['sha256'] or path.stat().st_size != item['bytes']:
            raise ValueError(f'Integrity mismatch: {item["path"]}')
    video = root / manifest['video']
    data = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)], timeout=30))
    v = next(s for s in data['streams'] if s['codec_type'] == 'video')
    a = next(s for s in data['streams'] if s['codec_type'] == 'audio')
    duration = float(data['format']['duration'])
    if v['width'] * 16 != v['height'] * 9 or not 15 <= duration <= 90 or v['codec_name'] != 'h264' or a['codec_name'] != 'aac':
        raise ValueError('Unexpected media format')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(video), '-f', 'null', '-'], check=True, timeout=120)
    return {'integrity': 'pass', 'decode': 'pass', 'width': v['width'], 'height': v['height'], 'duration': duration, 'professional_resolution': v['width'] >= 1080 and v['height'] >= 1920}


if __name__ == '__main__':
    print(json.dumps(verify(sys.argv[1]), indent=2))
