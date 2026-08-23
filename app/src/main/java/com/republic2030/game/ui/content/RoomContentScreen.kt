package com.republic2030.game.ui.content

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.Image
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.republic2030.game.content.LocalContentRuntime
import com.republic2030.game.content.RoomAsset

@Composable
fun RoomContentScreen(
    room: RoomAsset,
    modifier: Modifier = Modifier,
) {
    val runtime = LocalContentRuntime.current
    val context = LocalContext.current
    val legacyDrawableId = room.legacyDrawableName?.let { name ->
        context.resources.getIdentifier(name, "drawable", context.packageName)
    } ?: 0
    LaunchedEffect(room) {
        runtime.music.play(room)
    }

    Box(modifier = modifier.fillMaxSize()) {
        ContentAssetImage(
            loader = runtime.assetLoader,
            path = room.imagePath,
            contentDescription = room.description,
            modifier = Modifier.fillMaxSize(),
            onError = {
                if (legacyDrawableId != 0) {
                    Image(
                        painter = painterResource(legacyDrawableId),
                        contentDescription = room.description,
                        modifier = Modifier.fillMaxSize(),
                    )
                } else {
                    CircularProgressIndicator(
                        modifier = Modifier.align(Alignment.Center),
                    )
                }
            },
        )
        Text(
            text = room.description,
            modifier = Modifier
                .align(Alignment.BottomStart)
                .padding(16.dp),
        )
    }
}
