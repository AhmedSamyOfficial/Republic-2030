package com.republic2030.game

import android.content.Context
import com.republic2030.game.audio.AudioCue
import com.republic2030.game.audio.ContentMusicPlayer
import com.republic2030.game.audio.ContentSoundEffects
import com.republic2030.game.audio.MusicSection
import com.republic2030.game.audio.SectionMusic

/** Compatibility facade for existing screens and the new content-backed music player. */
class InteractiveAudioManager(context: Context) {
    private val musicPlayer = ContentMusicPlayer(context.applicationContext)
    private val soundEffects = ContentSoundEffects(context.applicationContext)
    private var currentSection: MusicSection = MusicSection.HOME

    fun start(section: MusicSection = currentSection) {
        currentSection = section
        musicPlayer.playPath(SectionMusic.pathFor(section))
    }

    fun playSection(section: MusicSection) = start(section)

    fun currentMusicSection(): MusicSection = currentSection

    fun setMuted(value: Boolean) {
        musicPlayer.setMuted(value)
        soundEffects.setMuted(value)
    }

    fun isMuted(): Boolean = musicPlayer.isMuted()

    fun setVolume(value: Float) = musicPlayer.setVolume(value)

    /** Button feedback is intentionally lightweight and does not allocate a new player. */
    fun play(event: AudioCue) = soundEffects.play(event)

    fun release() {
        musicPlayer.release()
        soundEffects.release()
    }
}
