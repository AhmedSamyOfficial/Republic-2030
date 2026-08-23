package com.republic2030.game.ui.content

import android.graphics.Bitmap
import androidx.compose.foundation.Image
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import com.republic2030.game.content.AssetLoader
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
fun ContentAssetImage(
    loader: AssetLoader,
    path: String,
    contentDescription: String?,
    modifier: Modifier = Modifier,
    contentScale: ContentScale = ContentScale.Crop,
    onError: @Composable (() -> Unit)? = null,
) {
    val bitmap by produceState<Bitmap?>(initialValue = null, loader, path) {
        value = withContext(Dispatchers.IO) {
            runCatching { loader.decodeBitmap(path) }.getOrNull()
        }
    }

    val current = bitmap
    if (current == null) {
        onError?.invoke()
        return
    }

    DisposableEffect(current) {
        onDispose {
            if (!current.isRecycled) current.recycle()
        }
    }

    Image(
        bitmap = current.asImageBitmap(),
        contentDescription = contentDescription,
        modifier = modifier,
        contentScale = contentScale,
    )
}
