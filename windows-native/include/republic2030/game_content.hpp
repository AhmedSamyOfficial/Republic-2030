#pragma once

#include <cstdint>
#include <filesystem>
#include <string>
#include <vector>
#include <utility>

namespace republic2030 {

struct AssetEntry {
    std::string path;
    std::uint64_t bytes{};
    std::string sha256;
    std::string runtimeUse;
};

struct ContentManifest {
    std::string packId;
    std::string version;
    std::vector<AssetEntry> files;
};

struct CountryScenarioSummary {
    std::string id;
    std::string iso3;
    std::string displayNameAr;
    std::string region;
    std::string summary;
    std::uint32_t chapterCount{};
};

struct GameState {
    std::string countryIso3 = "EGY";
    std::int32_t turn = 1;
    std::int32_t treasury = 100;
    std::int32_t stability = 60;
    std::int32_t legitimacy = 55;
    std::int32_t foodSecurity = 65;
};

class ContentStore {
public:
    explicit ContentStore(std::filesystem::path root);

    const std::filesystem::path& root() const noexcept { return root_; }
    ContentManifest loadManifest() const;
    std::vector<CountryScenarioSummary> loadCountrySummaries() const;
    bool exists(const std::string& relative) const;
    std::filesystem::path resolve(const std::string& relative) const;

private:
    std::filesystem::path root_;
};

class GameEngine {
public:
    explicit GameEngine(ContentStore content) : content_(std::move(content)) {}

    const GameState& state() const noexcept { return state_; }
    void advanceTurn();
    void applyDecision(const std::string& decisionId);

private:
    ContentStore content_;
    GameState state_{};
};

} // namespace republic2030
