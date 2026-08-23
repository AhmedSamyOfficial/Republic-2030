from pathlib import Path
from PIL import Image

SOURCE_DIRS = [
    Path('/home/ubuntu/republic-2030-native/app/src/main/res/drawable'),
    Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350/art/rooms'),
    Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350/art/regions'),
]
OUTPUT = Path('/home/ubuntu/republic-2030-native/app/src/main/assets/content350/art/hires')
OUTPUT.mkdir(parents=True, exist_ok=True)

names = [
    'strategic_world_map_2030.png', 'crisis_cell_symbolic.png',
    'republic_2030_icon.png', 'governance_council_symbolic.png', 'president_avatar_symbolic.png',
    'room_defense.png', 'room_intelligence.png', 'room_opposition.png', 'room_technology.png',
    'room_war_command.png', 'room_ai_strategy_lab.png', 'room_crisis_response.png',
    'room_diplomatic_council.png', 'room_society_media.png', 'room_supply_chain.png',
    'room_parliament_chamber.png', 'room_treasury_command.png', 'room_climate_resilience.png',
    'room_judicial_review.png', 'room_media_broadcast.png',
    'atlas_region_central.png', 'atlas_region_north.png', 'atlas_region_west.png',
    'atlas_region_east.png', 'atlas_region_south.png',
    'atlas_arctic_corridor.png', 'atlas_eurasian_landbridge.png', 'atlas_indian_ocean_routes.png',
    'atlas_pacific_arc.png', 'atlas_southern_ocean.png',
]

seen = set()
for name in names:
    src = next((d / name for d in SOURCE_DIRS if (d / name).is_file()), None)
    if src is None or name in seen:
        continue
    seen.add(name)
    with Image.open(src) as image:
        image = image.convert('RGB')
        width, height = image.size
        target_width = 4096 if width >= height else 2732
        target_height = round(height * target_width / width)
        upscaled = image.resize((target_width, target_height), Image.Resampling.LANCZOS)
        out = OUTPUT / name
        upscaled.save(out, format='PNG', optimize=True, compress_level=6)
        print(f'{name}: {width}x{height} -> {target_width}x{target_height} ({out.stat().st_size} bytes)')
