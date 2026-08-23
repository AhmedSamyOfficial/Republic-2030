#include "republic2030/game_content.hpp"

#include <fstream>
#include <regex>
#include <sstream>
#include <stdexcept>
#include <utility>

namespace republic2030 {
namespace {

std::string readText(const std::filesystem::path& path) {
    std::ifstream input(path, std::ios::binary);
    if (!input) throw std::runtime_error("Unable to read content file: " + path.string());
    std::ostringstream buffer;
    buffer << input.rdbuf();
    return buffer.str();
}

std::string firstString(const std::string& json, const std::string& key, std::size_t from = 0) {
    const std::regex pattern("\\\"" + key + "\\\"\\s*:\\s*\\\"([^\\\"]*)\\\"");
    std::smatch match;
    const auto begin = json.cbegin() + static_cast<std::ptrdiff_t>(from);
    if (!std::regex_search(begin, json.cend(), match, pattern)) return {};
    return match[1].str();
}

std::int32_t clamp(std::int32_t value, std::int32_t low, std::int32_t high) {
    return value < low ? low : (value > high ? high : value);
}

} // namespace

ContentStore::ContentStore(std::filesystem::path root) : root_(std::move(root)) {}

std::filesystem::path ContentStore::resolve(const std::string& relative) const {
    const auto clean = std::filesystem::path(relative).lexically_normal();
    if (clean.empty() || clean.is_absolute() || clean.string().find("..") != std::string::npos) {
        throw std::invalid_argument("Unsafe content path: " + relative);
    }
    return root_ / clean;
}

bool ContentStore::exists(const std::string& relative) const {
    return std::filesystem::is_regular_file(resolve(relative));
}

ContentManifest ContentStore::loadManifest() const {
    const auto json = readText(resolve("content_manifest.json"));
    ContentManifest manifest;
    manifest.packId = firstString(json, "pack_id");
    manifest.version = firstString(json, "version");

    const std::regex filePattern(
        R"REGEX("path"\s*:\s*"([^"]+)"\s*,\s*"bytes"\s*:\s*(\d+)\s*,\s*"sha256"\s*:\s*"([^"]+)"\s*,\s*"runtime_use"\s*:\s*"([^"]*)")REGEX");
    for (std::sregex_iterator it(json.begin(), json.end(), filePattern), end; it != end; ++it) {
        AssetEntry entry;
        entry.path = (*it)[1].str();
        entry.bytes = std::stoull((*it)[2].str());
        entry.sha256 = (*it)[3].str();
        entry.runtimeUse = (*it)[4].str();
        manifest.files.push_back(std::move(entry));
    }
    if (manifest.files.empty()) throw std::runtime_error("content manifest has no files");
    return manifest;
}

std::vector<CountryScenarioSummary> ContentStore::loadCountrySummaries() const {
    const auto json = readText(resolve("data/country_content_catalog.json"));
    std::vector<CountryScenarioSummary> countries;
    const std::regex countryPattern(
        R"REGEX("id"\s*:\s*"([^"]+)"\s*,\s*"iso3"\s*:\s*"([^"]+)"\s*,\s*"display_name_ar"\s*:\s*"([^"]+)"\s*,\s*"region"\s*:\s*"([^"]+)"\s*,\s*"content_type"\s*:\s*"[^"]+"\s*,\s*"summary"\s*:\s*"([^"]+)"\s*,\s*"chapters"\s*:\s*\[)REGEX");
    for (std::sregex_iterator it(json.begin(), json.end(), countryPattern), end; it != end; ++it) {
        CountryScenarioSummary item;
        item.id = (*it)[1].str();
        item.iso3 = (*it)[2].str();
        item.displayNameAr = (*it)[3].str();
        item.region = (*it)[4].str();
        item.summary = (*it)[5].str();
        item.chapterCount = 12;
        countries.push_back(std::move(item));
    }
    return countries;
}

void GameEngine::advanceTurn() {
    ++state_.turn;
    state_.treasury = clamp(state_.treasury + 5, 0, 1000);
    state_.stability = clamp(state_.stability - (state_.foodSecurity < 40 ? 3 : 0), 0, 100);
    state_.legitimacy = clamp(state_.legitimacy + (state_.stability >= 60 ? 1 : -1), 0, 100);
}

void GameEngine::applyDecision(const std::string& decisionId) {
    if (decisionId == "protect_food_reserve") {
        state_.treasury = clamp(state_.treasury - 12, 0, 1000);
        state_.foodSecurity = clamp(state_.foodSecurity + 8, 0, 100);
        state_.legitimacy = clamp(state_.legitimacy + 2, 0, 100);
    } else if (decisionId == "emergency_austerity") {
        state_.treasury = clamp(state_.treasury + 18, 0, 1000);
        state_.stability = clamp(state_.stability - 8, 0, 100);
        state_.legitimacy = clamp(state_.legitimacy - 5, 0, 100);
    } else if (decisionId == "regional_guarantees") {
        state_.treasury = clamp(state_.treasury - 6, 0, 1000);
        state_.legitimacy = clamp(state_.legitimacy + 3, 0, 100);
    }
}

} // namespace republic2030
