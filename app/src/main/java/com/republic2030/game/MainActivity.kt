package com.republic2030.game

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.republic2030.game.content.ContentRuntimeProvider
import com.republic2030.game.content.RoomAsset
import com.republic2030.game.ui.content.RoomContentScreen

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                ContentRuntimeProvider(this@MainActivity) {
                    RepublicContentPreview()
                }
            }
        }
    }
}

@Composable
private fun RepublicContentPreview() {
    var selectedRoom by rememberSaveable { mutableStateOf(RoomAsset.COMMAND_CENTER.name) }
    val room = RoomAsset.valueOf(selectedRoom)

    Surface(modifier = Modifier.fillMaxSize()) {
        Column(
            modifier = Modifier.fillMaxSize(),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            RoomContentScreen(
                room = room,
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
            )
            LazyRow(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(8.dp),
            ) {
                items(RoomAsset.values(), key = RoomAsset::name) { candidate ->
                    Button(
                        onClick = { selectedRoom = candidate.name },
                        modifier = Modifier.padding(horizontal = 4.dp),
                    ) {
                        Text(candidate.description)
                    }
                }
            }
            Row(modifier = Modifier.padding(horizontal = 16.dp, vertical = 8.dp)) {
                Text(
                    text = "حزمة المحتوى: ${room.name} — الصورة والموسيقى محملتان من assets/content350",
                    style = MaterialTheme.typography.labelMedium,
                )
            }
        }
    }
}
