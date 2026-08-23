package com.republic2030.game.content

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.util.Log
import androidx.annotation.WorkerThread
import java.io.BufferedInputStream
import java.io.FileNotFoundException
import java.io.InputStream
import java.security.MessageDigest
import java.util.concurrent.ConcurrentHashMap
import org.json.JSONArray
import org.json.JSONObject

/**
 * Reads the shipped content pack from Android assets. It never assumes an asset exists:
 * callers receive null for optional content and a descriptive exception for required content.
 * All disk and bitmap work must happen off the main thread.
 */
class AssetLoader(
    private val context: Context,
    private val assetRoot: String = PACK_ROOT,
) {
    companion object {
        const val PACK_ROOT = "content350"
        const val MANIFEST_PATH = "$PACK_ROOT/content_manifest.json"
        private const val TAG = "RepublicAssetLoader"
    }

    private val manifestCache = lazy(LazyThreadSafetyMode.SYNCHRONIZED) { readManifest() }
    private val byteCache = ConcurrentHashMap<String, ByteArray>()

    val manifest: ContentManifest
        get() = manifestCache.value

    fun resolve(relativePath: String): String {
        val normalized = relativePath.trim().trimStart('/')
        require(normalized.isNotEmpty()) { "Asset path must not be empty" }
        manifest.require(normalized)
        return "$assetRoot/$normalized"
    }

    fun exists(relativePath: String): Boolean = runCatching {
        context.assets.open(resolve(relativePath)).use { true }
    }.getOrDefault(false)

    /** Returns a descriptor when the APK stores the asset uncompressed. */
    fun openFd(relativePath: String): android.content.res.AssetFileDescriptor =
        context.assets.openFd(resolve(relativePath))

    @WorkerThread
    fun open(relativePath: String): InputStream =
        context.assets.open(resolve(relativePath), android.content.res.AssetManager.ACCESS_STREAMING)

    @WorkerThread
    fun readBytes(relativePath: String, verifySha256: Boolean = true): ByteArray {
        val normalized = relativePath.trim().trimStart('/')
        val cached = byteCache[normalized]
        if (cached != null) return cached
        val bytes = open(normalized).use(InputStream::readBytes)
        if (verifySha256) verify(normalized, bytes)
        byteCache[normalized] = bytes
        return bytes
    }

    @WorkerThread
    fun readText(relativePath: String, verifySha256: Boolean = true): String =
        readBytes(relativePath, verifySha256).toString(Charsets.UTF_8)

    @WorkerThread
    fun decodeBitmap(relativePath: String, verifySha256: Boolean = false): Bitmap? {
        if (verifySha256) {
            val bytes = readBytes(relativePath, verifySha256 = true)
            return BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
        }
        // BitmapFactory streams the compressed PNG; do not cache large images as ByteArray by default.
        return open(relativePath).use { input ->
            BitmapFactory.decodeStream(BufferedInputStream(input))
        }
    }

    fun verify(relativePath: String, bytes: ByteArray): Boolean {
        val expected = manifest.require(relativePath).sha256.lowercase()
        val actual = sha256(bytes)
        check(actual == expected) {
            "Asset checksum mismatch for $relativePath: expected=$expected actual=$actual"
        }
        return true
    }

    @WorkerThread
    fun verifyAll(onProgress: (checked: Int, total: Int) -> Unit = { _, _ -> }): List<String> {
        val failures = mutableListOf<String>()
        val all = manifest.assets
        all.forEachIndexed { index, asset ->
            try {
                val bytes = open(asset.path).use(InputStream::readBytes)
                verify(asset.path, bytes)
            } catch (error: Throwable) {
                Log.e(TAG, "Unable to verify ${asset.path}", error)
                failures += asset.path
            }
            onProgress(index + 1, all.size)
        }
        return failures
    }

    private fun readManifest(): ContentManifest {
        val json = context.assets.open(MANIFEST_PATH).use(InputStream::readBytes)
            .toString(Charsets.UTF_8)
        val root = JSONObject(json)
        val files = root.optJSONArray("files") ?: JSONArray()
        val assets = buildList(files.length()) {
            for (index in 0 until files.length()) {
                val item = files.getJSONObject(index)
                add(
                    ContentAsset(
                        path = item.getString("path"),
                        bytes = item.getLong("bytes"),
                        sha256 = item.getString("sha256"),
                        runtimeUse = item.optString("runtime_use"),
                    ),
                )
            }
        }
        check(assets.isNotEmpty()) { "Content manifest contains no files" }
        return ContentManifest(
            packId = root.optString("pack_id", "unknown"),
            version = root.optString("version", "unknown"),
            notice = root.optString("notice", ""),
            assets = assets,
        )
    }

    private fun sha256(bytes: ByteArray): String =
        MessageDigest.getInstance("SHA-256")
            .digest(bytes)
            .joinToString(separator = "") { byte -> "%02x".format(byte) }
}

class RequiredAssetMissingException(path: String) :
    FileNotFoundException("Required content asset is missing: $path")
