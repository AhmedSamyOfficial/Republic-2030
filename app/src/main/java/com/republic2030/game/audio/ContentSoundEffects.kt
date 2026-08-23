package com.republic2030.game.audio

import android.content.Context
import android.media.AudioAttributes
import android.media.SoundPool
import android.util.Log

/** Short UI/event cues. Long-form music is handled by ContentMusicPlayer. */
class ContentSoundEffects(context: Context) {
    private val appContext = context.applicationContext
    private val pool = SoundPool.Builder()
        .setMaxStreams(3)
        .setAudioAttributes(
            AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_GAME)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
                .build(),
        )
        .build()
    private val loaded = mutableMapOf<AudioCue, Int>()
    private var muted = false

    init {
        load(AudioCue.TAP, "operation_success")
        load(AudioCue.CONFIRM, "operation_success")
        load(AudioCue.SUCCESS, "operation_success")
        load(AudioCue.WARNING, "operation_alert")
        load(AudioCue.CRISIS, "operation_alert")
    }

    fun setMuted(value: Boolean) {
        muted = value
        if (value) pool.autoPause() else pool.autoResume()
    }

    fun play(cue: AudioCue) {
        if (muted) return
        val soundId = loaded[cue] ?: return
        pool.play(soundId, 0.75f, 0.75f, 1, 0, 1f)
    }

    fun release() {
        pool.release()
        loaded.clear()
    }

    private fun load(cue: AudioCue, resourceName: String) {
        val resourceId = appContext.resources.getIdentifier(
            resourceName,
            "raw",
            appContext.packageName,
        )
        if (resourceId == 0) {
            Log.w("RepublicSoundEffects", "Missing raw cue: $resourceName")
            return
        }
        loaded[cue] = pool.load(appContext, resourceId, 1)
    }
}
