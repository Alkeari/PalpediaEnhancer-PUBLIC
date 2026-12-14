#include <PalpediaSettingsMerge.hpp>

#include <unordered_map>
#include <unordered_set>
#include <vector>

namespace PalpediaEnhancer
{
    namespace
    {
        auto SplitLines(const std::string& text) -> std::vector<std::string>
        {
            std::vector<std::string> lines{};
            size_t pos = 0;
            while (pos < text.size())
            {
                auto end = text.find('\n', pos);
                if (end == std::string::npos)
                {
                    end = text.size();
                }
                auto line = text.substr(pos, end - pos);
                if (!line.empty() && line.back() == '\r')
                {
                    line.pop_back();
                }
                lines.push_back(std::move(line));
                pos = end + 1;
            }
            return lines;
        }

        // "Key=value" -> "Key"; comments, section headers and blank lines -> "".
        auto KeyOf(const std::string& line) -> std::string
        {
            const auto first = line.find_first_not_of(" \t");
            if (first == std::string::npos || line[first] == ';' || line[first] == '#' || line[first] == '[')
            {
                return {};
            }
            const auto equals = line.find('=');
            if (equals == std::string::npos)
            {
                return {};
            }
            auto key = line.substr(first, equals - first);
            while (!key.empty() && (key.back() == ' ' || key.back() == '\t'))
            {
                key.pop_back();
            }
            return key;
        }
    } // namespace

    auto MergeSettingsComments(const std::string& templateText, const std::string& current) -> std::string
    {
        std::string body = current;
        if (body.size() >= 3 && body.compare(0, 3, "\xEF\xBB\xBF") == 0)
        {
            body.erase(0, 3);
        }
        const std::string eol = body.find("\r\n") != std::string::npos ? "\r\n" : "\n";

        std::unordered_map<std::string, std::string> values{};
        std::vector<std::string> order{};
        for (const auto& line : SplitLines(body))
        {
            if (const auto key = KeyOf(line); !key.empty() && values.emplace(key, line).second)
            {
                order.push_back(key);
            }
        }

        std::string result{};
        std::unordered_set<std::string> placed{};
        for (const auto& line : SplitLines(templateText))
        {
            const auto key = KeyOf(line);
            const auto found = key.empty() ? values.end() : values.find(key);
            result += found == values.end() ? line : found->second;
            result += eol;
            if (found != values.end())
            {
                placed.insert(key);
            }
        }
        for (const auto& key : order)
        {
            if (!placed.contains(key))
            {
                result += values[key] + eol;
            }
        }
        return result;
    }
} // namespace PalpediaEnhancer
