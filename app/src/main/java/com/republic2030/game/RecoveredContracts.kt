package com.republic2030.game

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import java.util.Locale

data class GameProfile(
    val country: String = "اتحاد النيل الجديد",
    val language: String = "ar",
    val leaderName: String = "أحمد سامي",
    val leaderRole: String = "رئيس الحكومة الانتقالية",
    val government: String = "جمهوري",
    val constitution: String = "دستور انتقالي مدني",
    val politicalParty: String = "حزب إعادة البناء الوطني",
    val ideology: String = "ديمقراطية اجتماعية",
)

object GameProfileStore {
    fun load(context: Context): GameProfile = GameProfile()
    fun save(context: Context, profile: GameProfile) = Unit
}

data class CountryProfile(
    val name: String,
    val capital: String,
    val region: String,
    val populationMillions: Double,
    val areaKm2: Long,
)

object CountryProfileCatalog {
    val all: List<CountryProfile> = listOf(
        CountryProfile("اتحاد النيل الجديد", "نوفا القاهرة", "أفريقيا", 112.0, 1100000),
        CountryProfile("جمهورية الساحل الأزرق", "أوريليا", "أمريكا الجنوبية", 38.0, 540000),
        CountryProfile("اتحاد السهوب الشمالية", "فالين", "آسيا", 74.0, 2300000),
        CountryProfile("جمهورية الجزر المتحدة", "ماريس", "أوقيانوسيا", 19.0, 180000),
    )
}

val UN_MEMBER_STATES: List<String> = CountryProfileCatalog.all.map { it.name }

enum class TranslationKey { OFFICE_TITLE, TERM_LABEL, SOVEREIGNTY_CENTER, CRISIS_ROOM, TREASURY, PEOPLE, STABILITY, URGENT_DECISIONS }

fun translate(key: TranslationKey, language: String): String = when (key) {
    TranslationKey.OFFICE_TITLE -> if (language == "ar") "مكتب القيادة المركزية" else "Central Leadership Office"
    TranslationKey.TERM_LABEL -> if (language == "ar") "الدورة 01" else "TERM 01"
    TranslationKey.SOVEREIGNTY_CENTER -> if (language == "ar") "مركز السيادة" else "SOVEREIGNTY CENTER"
    TranslationKey.CRISIS_ROOM -> if (language == "ar") "غرفة الأزمات" else "CRISIS ROOM"
    TranslationKey.TREASURY -> if (language == "ar") "الخزينة" else "TREASURY"
    TranslationKey.PEOPLE -> if (language == "ar") "الشعب" else "PEOPLE"
    TranslationKey.STABILITY -> if (language == "ar") "الاستقرار" else "STABILITY"
    TranslationKey.URGENT_DECISIONS -> if (language == "ar") "قرارات عاجلة" else "URGENT DECISIONS"
}

fun localizedNavLabel(item: String, language: String): String = item
fun isRtlLanguage(language: String): Boolean = language.lowercase(Locale.ROOT).startsWith("ar") || language.startsWith("fa") || language.startsWith("ur")

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
val ExposedMaterialFieldColors
    @Composable get() = androidx.compose.material3.ExposedDropdownMenuDefaults.textFieldColors(
        focusedContainerColor = Color(0xFF20314A),
        unfocusedContainerColor = Color(0xFF20314A),
        focusedTextColor = Color.White,
        unfocusedTextColor = Color.White,
    )
