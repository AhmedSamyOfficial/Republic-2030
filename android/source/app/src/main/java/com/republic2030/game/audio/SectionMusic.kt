package com.republic2030.game.audio

import com.republic2030.game.content.RoomAsset

object SectionMusic {
    const val FALLBACK_PATH = "audio/music/command_center_180s.mp3"

    private val bySection: Map<MusicSection, String> = mapOf(
        MusicSection.HOME to FALLBACK_PATH,
        MusicSection.PRESIDENCY to "audio/music/parliament_chamber_180s.mp3",
        MusicSection.COMMAND_CENTER to "audio/music/command_center_180s.mp3",
        MusicSection.WAR_COMMAND to "audio/music/war_command_180s.mp3",
        MusicSection.INTELLIGENCE to "audio/music/intelligence_analysis_180s.mp3",
        MusicSection.DEFENSE to "audio/music/war_command_180s.mp3",
        MusicSection.OPPOSITION_MEDIA to "audio/music/opposition_media_180s.mp3",
        MusicSection.TECHNOLOGY to "audio/music/technology_lab_180s.mp3",
        MusicSection.DIPLOMATIC_COUNCIL to "audio/music/diplomatic_council_180s.mp3",
        MusicSection.SUPPLY_CHAIN to "audio/music/supply_chain_180s.mp3",
        MusicSection.CLIMATE_RESILIENCE to "audio/music/climate_resilience_180s.mp3",
        MusicSection.CRISIS_RESPONSE to "audio/music/crisis_response_180s.mp3",
        MusicSection.PARLIAMENT to "audio/music/parliament_chamber_180s.mp3",
    )

    fun pathFor(section: MusicSection): String = bySection[section] ?: FALLBACK_PATH

    fun pathFor(room: RoomAsset): String = room.musicPath

    fun all(): Map<MusicSection, String> = bySection.toMap()
}
