package com.republic2030.game.content

/**
 * Immutable description of one asset declared by assets/content350/content_manifest.json.
 */
data class ContentAsset(
    val path: String,
    val bytes: Long,
    val sha256: String,
    val runtimeUse: String,
)

data class ContentManifest(
    val packId: String,
    val version: String,
    val notice: String,
    val assets: List<ContentAsset>,
) {
    private val byPath: Map<String, ContentAsset> by lazy(LazyThreadSafetyMode.PUBLICATION) {
        assets.associateBy(ContentAsset::path)
    }

    fun find(path: String): ContentAsset? = byPath[path]

    fun require(path: String): ContentAsset =
        find(path) ?: error("Asset is not declared in content manifest: $path")

    fun pathsUnder(prefix: String): List<String> =
        assets.asSequence()
            .map(ContentAsset::path)
            .filter { it.startsWith(prefix) }
            .toList()
}
