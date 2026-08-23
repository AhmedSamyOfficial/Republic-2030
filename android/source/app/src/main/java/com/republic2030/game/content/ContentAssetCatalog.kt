package com.republic2030.game.content

/** Logical asset identifiers used by Compose screens and game engines. */
enum class RoomAsset(
    val imagePath: String,
    val musicPath: String,
    val description: String,
    val legacyDrawableName: String? = null,
) {
    COMMAND_CENTER(
        imagePath = "art/hires/strategic_world_map_2030.png",
        musicPath = "audio/music/command_center_180s.mp3",
        description = "مركز القيادة الرئيسي",
    ),
    WAR_COMMAND(
        imagePath = "art/rooms/room_war_command.png",
        musicPath = "audio/music/war_command_180s.mp3",
        description = "غرفة العمليات الاستراتيجية",
    ),
    INTELLIGENCE(
        imagePath = "art/hires/room_judicial_review.png",
        musicPath = "audio/music/intelligence_analysis_180s.mp3",
        description = "مركز الاستخبارات والتحليل",
        legacyDrawableName = "room_intelligence",
    ),
    DEFENSE(
        imagePath = "art/rooms/room_defense.png",
        musicPath = "audio/music/war_command_180s.mp3",
        description = "غرفة الجاهزية والدفاع",
        legacyDrawableName = "room_defense",
    ),
    OPPOSITION_MEDIA(
        imagePath = "art/hires/room_media_broadcast.png",
        musicPath = "audio/music/opposition_media_180s.mp3",
        description = "غرفة المعارضة والإعلام",
    ),
    TECHNOLOGY(
        imagePath = "art/rooms/room_technology.png",
        musicPath = "audio/music/technology_lab_180s.mp3",
        description = "مختبر التكنولوجيا والبحث",
        legacyDrawableName = "room_technology",
    ),
    DIPLOMATIC_COUNCIL(
        imagePath = "art/rooms/room_diplomatic_council.png",
        musicPath = "audio/music/diplomatic_council_180s.mp3",
        description = "المجلس الدبلوماسي",
        legacyDrawableName = "room_diplomatic_council",
    ),
    SUPPLY_CHAIN(
        imagePath = "art/hires/room_treasury_command.png",
        musicPath = "audio/music/supply_chain_180s.mp3",
        description = "غرفة الاقتصاد وسلسلة الإمداد",
    ),
    CLIMATE_RESILIENCE(
        imagePath = "art/hires/room_climate_resilience.png",
        musicPath = "audio/music/climate_resilience_180s.mp3",
        description = "غرفة المناخ والاستجابة للكوارث",
    ),
    CRISIS_RESPONSE(
        imagePath = "art/rooms/room_crisis_response.png",
        musicPath = "audio/music/crisis_response_180s.mp3",
        description = "خلية الاستجابة للأزمات",
        legacyDrawableName = "room_crisis_response",
    ),
    PARLIAMENT(
        imagePath = "art/hires/room_parliament_chamber.png",
        musicPath = "audio/music/parliament_chamber_180s.mp3",
        description = "قاعة البرلمان",
    ),
}

enum class RegionAtlasAsset(val imagePath: String, val title: String) {
    NORTH("art/regions/atlas_region_north.png", "الأطلس الشمالي"),
    SOUTH("art/regions/atlas_region_south.png", "الأطلس الجنوبي"),
    EAST("art/regions/atlas_region_east.png", "الأطلس الشرقي"),
    WEST("art/regions/atlas_region_west.png", "الأطلس الغربي"),
    CENTRAL("art/regions/atlas_region_central.png", "الأطلس المركزي"),
    EURASIAN("art/hires/atlas_eurasian_landbridge.png", "الممر الأوراسي"),
    INDIAN_OCEAN("art/hires/atlas_indian_ocean_routes.png", "طرق المحيط الهندي"),
    PACIFIC("art/hires/atlas_pacific_arc.png", "قوس المحيط الهادئ"),
    SOUTHERN_OCEAN("art/hires/atlas_southern_ocean.png", "الممر الجنوبي"),
}

object ContentAssetCatalog {
    const val COUNTRY_CATALOG_PATH = "data/country_content_catalog.json"
    const val EVENT_DECK_PATH = "data/event_deck.json"

    fun room(room: RoomAsset): Pair<String, String> = room.imagePath to room.musicPath
}
