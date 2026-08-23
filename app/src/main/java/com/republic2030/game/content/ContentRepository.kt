package com.republic2030.game.content

import org.json.JSONArray
import org.json.JSONObject

/** Typed view of the 350MB content pack used by simulation and UI. */
data class CountryScenario(
    val id: String,
    val iso3: String,
    val displayNameAr: String,
    val region: String,
    val contentType: String,
    val summary: String,
    val chapters: List<ScenarioChapter>,
    val tags: List<String>,
)

data class ScenarioChapter(
    val chapter: Int,
    val title: String,
    val premise: String,
    val decisionPrompt: String,
    val recommendedAction: String,
    val tradeoffs: List<String>,
    val successCondition: String,
    val failureCondition: String,
)

data class ScenarioChoice(
    val id: String,
    val label: String,
    val effects: Map<String, Int>,
)

data class ScheduledScenarioEvent(
    val eventId: String,
    val title: String,
    val premise: String,
    val turnMin: Int,
    val stabilityBelow: Int,
    val requiredTag: String,
    val choices: List<ScenarioChoice>,
    val sourceNote: String,
)

class ContentRepository(private val loader: AssetLoader) {
    private val countriesCache = lazy(LazyThreadSafetyMode.SYNCHRONIZED) { loadCountries() }
    private val eventsCache = lazy(LazyThreadSafetyMode.SYNCHRONIZED) { loadEvents() }

    val countries: List<CountryScenario>
        get() = countriesCache.value

    val events: List<ScheduledScenarioEvent>
        get() = eventsCache.value

    fun countryByIso3(iso3: String): CountryScenario? =
        countries.firstOrNull { it.iso3.equals(iso3, ignoreCase = true) }

    fun countryById(id: String): CountryScenario? =
        countries.firstOrNull { it.id == id }

    fun eventsFor(turn: Int, stability: Int, tags: Set<String>): List<ScheduledScenarioEvent> =
        events.filter { event ->
            turn >= event.turnMin && stability <= event.stabilityBelow &&
                (event.requiredTag.isBlank() || event.requiredTag in tags)
        }

    private fun loadCountries(): List<CountryScenario> {
        val root = JSONObject(loader.readText(ContentAssetCatalog.COUNTRY_CATALOG_PATH))
        val array = root.optJSONArray("countries") ?: JSONArray()
        return buildList(array.length()) {
            for (index in 0 until array.length()) {
                add(array.getJSONObject(index).toCountryScenario())
            }
        }
    }

    private fun loadEvents(): List<ScheduledScenarioEvent> {
        val root = JSONObject(loader.readText(ContentAssetCatalog.EVENT_DECK_PATH))
        val array = root.optJSONArray("events") ?: JSONArray()
        return buildList(array.length()) {
            for (index in 0 until array.length()) {
                add(array.getJSONObject(index).toScheduledEvent())
            }
        }
    }

    private fun JSONObject.toCountryScenario(): CountryScenario {
        val chaptersJson = optJSONArray("chapters") ?: JSONArray()
        val chapters = buildList(chaptersJson.length()) {
            for (index in 0 until chaptersJson.length()) {
                val chapter = chaptersJson.getJSONObject(index)
                add(
                    ScenarioChapter(
                        chapter = chapter.getInt("chapter"),
                        title = chapter.getString("title"),
                        premise = chapter.getString("premise"),
                        decisionPrompt = chapter.getString("decision_prompt"),
                        recommendedAction = chapter.getString("recommended_action"),
                        tradeoffs = chapter.getStringList("tradeoffs"),
                        successCondition = chapter.getString("success_condition"),
                        failureCondition = chapter.getString("failure_condition"),
                    ),
                )
            }
        }
        return CountryScenario(
            id = getString("id"),
            iso3 = getString("iso3"),
            displayNameAr = getString("display_name_ar"),
            region = getString("region"),
            contentType = getString("content_type"),
            summary = getString("summary"),
            chapters = chapters,
            tags = getStringList("tags"),
        )
    }

    private fun JSONObject.toScheduledEvent(): ScheduledScenarioEvent {
        val trigger = optJSONObject("trigger") ?: JSONObject()
        val choicesJson = optJSONArray("choices") ?: JSONArray()
        val choices = buildList(choicesJson.length()) {
            for (index in 0 until choicesJson.length()) {
                val choice = choicesJson.getJSONObject(index)
                val effectsJson = choice.optJSONObject("effects") ?: JSONObject()
                val effects = effectsJson.keys().asSequence().associateWith { key ->
                    effectsJson.optInt(key)
                }
                add(
                    ScenarioChoice(
                        id = choice.getString("id"),
                        label = choice.getString("label"),
                        effects = effects,
                    ),
                )
            }
        }
        return ScheduledScenarioEvent(
            eventId = getString("event_id"),
            title = getString("title"),
            premise = getString("premise"),
            turnMin = trigger.optInt("turn_min", 1),
            stabilityBelow = trigger.optInt("stability_below", 100),
            requiredTag = trigger.optString("requires_any_tag", ""),
            choices = choices,
            sourceNote = optString("source_note"),
        )
    }

    private fun JSONObject.getStringList(key: String): List<String> {
        val array = optJSONArray(key) ?: return emptyList()
        return buildList(array.length()) {
            for (index in 0 until array.length()) add(array.getString(index))
        }
    }
}
