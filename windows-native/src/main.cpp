#include "republic2030/game_content.hpp"

#include <iostream>
#include <string>

int main(int argc, char** argv) {
    try {
        const std::filesystem::path executableDir =
            std::filesystem::absolute(argv[0]).parent_path();
        const auto contentRoot = executableDir / "assets" / "content350";
        republic2030::ContentStore content(contentRoot);
        const auto manifest = content.loadManifest();
        const auto countries = content.loadCountrySummaries();

        republic2030::GameEngine engine(content);
        std::cout << "Republic 2030 Windows native core\n"
                  << "Content pack: " << manifest.packId << " " << manifest.version << "\n"
                  << "Manifest files: " << manifest.files.size() << "\n"
                  << "Country scenarios: " << countries.size() << "\n";

        engine.applyDecision("protect_food_reserve");
        engine.advanceTurn();
        const auto& state = engine.state();
        std::cout << "Turn: " << state.turn
                  << " | Treasury: " << state.treasury
                  << " | Stability: " << state.stability
                  << " | Legitimacy: " << state.legitimacy
                  << " | Food security: " << state.foodSecurity << "\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "Republic 2030 startup error: " << error.what() << "\n";
        return 1;
    }
}
