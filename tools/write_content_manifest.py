import hashlib
import json
from pathlib import Path

root = Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350')
entries = []
for path in sorted(root.rglob('*')):
    if not path.is_file() or path.name in {'content_manifest.json'}:
        continue
    rel = path.relative_to(root).as_posix()
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if rel.startswith('art/rooms/'):
        use = 'خلفية غرفة استراتيجية قابلة للعرض داخل اللعبة'
    elif rel.startswith('art/regions/'):
        use = 'لوحة أطلس لمسارات أو أقاليم الخريطة الاستراتيجية'
    elif rel.startswith('art/hires/'):
        use = 'نسخة عالية الدقة للأجهزة الكبيرة وشاشات الخرائط'
    elif rel.startswith('audio/music/'):
        use = 'موسيقى تفاعلية مرتبطة بالغرفة أو حالة اللعب'
    elif rel.startswith('data/'):
        use = 'بيانات سيناريوهات وأحداث يقرأها مجدول المحاكاة'
    else:
        use = 'توثيق حزمة المحتوى'
    entries.append({'path': rel, 'bytes': path.stat().st_size, 'sha256': digest, 'runtime_use': use})
manifest = {
    'pack_id': 'republic-2030-content-350',
    'version': '350.1',
    'notice': 'الأحداث والقصص خيالية لأغراض المحاكاة. الصور والموسيقى أصلية مخصصة للعبة.',
    'load_groups': {
        'rooms': 'art/rooms',
        'high_resolution': 'art/hires',
        'regions': 'art/regions',
        'music': 'audio/music',
        'simulation_data': 'data',
    },
    'files': entries,
    'total_payload_bytes': sum(item['bytes'] for item in entries),
}
out = root / 'content_manifest.json'
out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'files': len(entries), 'bytes': manifest['total_payload_bytes'], 'manifest': str(out)}, ensure_ascii=False))
