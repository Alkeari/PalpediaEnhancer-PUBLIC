#pragma once

#include <string>

namespace PalpediaEnhancer
{
    // Settings.ini in the game's language: the translated template's text with every key=value line
    // the player has put back in place of the template's default. A key the template does not know
    // stays at the end, so nothing the player wrote is lost. Line endings follow the player's file.
    // No engine dependency, so tests/SettingsMerge compiles it alone.
    auto MergeSettingsComments(const std::string& templateText, const std::string& current) -> std::string;
} // namespace PalpediaEnhancer
