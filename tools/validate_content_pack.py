import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350')
manifest = json.loads((ROOT / 'content_manifest.json').read_text(encoding='utf-8'))
assert manifest['pack_id'] == 'republic-2030-content-350'
assert manifest['version'] == '350.1'
assert manifest['files'], 'manifest must contain files'

for item in manifest['files']:
    path = ROOT / item['path']
    assert path.is_file(), f'missing asset: {item["path"]}'
    assert path.stat().st_size == item['bytes'], f'size mismatch: {item["path"]}'
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == item['sha256'], f'sha mismatch: {item["path"]}'

countries = json.loads((ROOT / 'data/country_content_catalog.json').read_text(encoding='utf-8'))['countries']
events = json.loads((ROOT / 'data/event_deck.json').read_text(encoding='utf-8'))['events']
assert len(countries) >= 193, f'country scenarios: {len(countries)}'
assert len({c['iso3'] for c in countries}) == len(countries), 'duplicate country code'
assert len(events) >= 200, f'events: {len(events)}'
assert all(len(c['chapters']) == 12 for c in countries), 'country chapter count mismatch'

music = sorted((ROOT / 'audio/music').glob('*.mp3'))
assert len(music) >= 10, f'music tracks: {len(music)}'
for path in music:
    probe = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', str(path)],
        check=True,
        capture_output=True,
        text=True,
    )
    duration = float(probe.stdout.strip())
    assert duration >= 150.0, f'track too short: {path.name} ({duration:.1f}s)'

print(json.dumps({
    'manifest_files': len(manifest['files']),
    'manifest_bytes': sum(item['bytes'] for item in manifest['files']),
    'country_scenarios': len(countries),
    'events': len(events),
    'music_tracks': len(music),
    'status': 'PASS',
}, ensure_ascii=False, indent=2))
