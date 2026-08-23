package com.republic2030.game.content

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.staticCompositionLocalOf
import com.republic2030.game.audio.ContentMusicPlayer

class ContentRuntime(context: Context) {
    private val appContext = context.applicationContext
    val assetLoader: AssetLoader = AssetLoader(appContext)
    val repository: ContentRepository = ContentRepository(assetLoader)
    val music: ContentMusicPlayer = ContentMusicPlayer(appContext, assetLoader)

    fun release() = music.release()
}

val LocalContentRuntime = staticCompositionLocalOf<ContentRuntime> {
    error("ContentRuntimeProvider must wrap the game root")
}

@Composable
fun ContentRuntimeProvider(
    context: Context,
    content: @Composable () -> Unit,
) {
    val runtime = androidx.compose.runtime.remember(context.applicationContext) {
        ContentRuntime(context.applicationContext)
    }
    DisposableEffect(runtime) {
        onDispose { runtime.release() }
    }
    CompositionLocalProvider(LocalContentRuntime provides runtime, content = content)
}
