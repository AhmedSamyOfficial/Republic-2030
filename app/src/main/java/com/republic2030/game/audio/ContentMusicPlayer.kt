package com.republic2030.game.audio

import android.content.Context
import android.media.AudioAttributes
import android.media.MediaPlayer
import android.util.Log
import java.io.File
import java.io.FileOutputStream
import java.util.concurrent.ConcurrentHashMap
import com.republic2030.game.content.AssetLoader
import com.republic2030.game.content.RoomAsset

/** Plays MP3 tracks from assets/content350/audio/music, with a cache fallback for compressed assets. */
class ContentMusicPlayer(
    context: Context,
    private val assets: AssetLoader = AssetLoader(context.applicationContext),
) {
    companion object {
        private const val TAG = "RepublicContentMusic"
    }

    private val appContext = context.applicationContext
    private var player: MediaPlayer? = null
    private var currentTrack: String? = null
    private var muted = false
    private var volume = 0.42f
    private val copiedTracks = ConcurrentHashMap<String, File>()

    @Synchronized
    fun play(room: RoomAsset) = playPath(room.musicPath)

    @Synchronized
    fun playPath(path: String, loop: Boolean = true) {
        if (muted) return
        if (currentTrack == path && player?.isPlaying == true) return
        stopInternal()
        val next = runCatching {
            MediaPlayer().apply {
                setAudioAttributes(
                    AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_GAME)
                        .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC)
                        .build(),
                )
                setDataSourceForAsset(path, this)
                isLooping = loop
                setVolume(volume, volume)
                setOnCompletionListener { completed ->
                    if (!completed.isLooping) completed.release()
                }
                prepare()
            }
        }.onFailure { error ->
            Log.e(TAG, "Unable to play content track: $path", error)
        }.getOrNull()
        player = next
        currentTrack = if (next != null) path else null
        next?.start()
    }

    @Synchronized
    fun setMuted(value: Boolean) {
        muted = value
        if (value) player?.pause() else player?.start()
    }

    @Synchronized
    fun setVolume(value: Float) {
        volume = value.coerceIn(0f, 1f)
        player?.setVolume(volume, volume)
    }

    fun isMuted(): Boolean = muted

    fun currentTrack(): String? = currentTrack

    @Synchronized
    fun stop() = stopInternal()

    @Synchronized
    fun release() = stopInternal()

    private fun setDataSourceForAsset(path: String, mediaPlayer: MediaPlayer) {
        runCatching {
            val descriptor = assets.openFd(path)
            descriptor.use {
                mediaPlayer.setDataSource(it.fileDescriptor, it.startOffset, it.length)
            }
        }.getOrElse {
            val cached = copiedTracks[path] ?: copyToCache(path).also { copiedTracks[path] = it }
            mediaPlayer.setDataSource(cached.absolutePath)
        }
    }

    private fun copyToCache(path: String): File {
        val safeName = path.substringAfterLast('/').replace(Regex("[^A-Za-z0-9._-]"), "_")
        val file = File(appContext.cacheDir, "content350_$safeName")
        if (!file.exists() || file.length() == 0L) {
            assets.open(path).use { input ->
                FileOutputStream(file).use { output -> input.copyTo(output) }
            }
        }
        return file
    }

    private fun stopInternal() {
        player?.runCatching {
            if (isPlaying) pause()
            stop()
            release()
        }
        player = null
        currentTrack = null
    }
}
