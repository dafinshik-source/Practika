// Тема 04: парсер CSV-строки (без поддержки кавычек)
#include <iostream>
#include <string>
#include <vector>

// 1-й метод: делит строку по запятым
std::vector<std::string> split_csv(const std::string& line) {
    std::vector<std::string> parts;
    std::string current;
    for (char c : line) {
        if (c == ',') {
            parts.push_back(current);
            current.clear();
        } else {
            current += c;
        }
    }
    parts.push_back(current); // последнее поле
    return parts;
}

// 2-й метод: поле по номеру (с нуля); вне диапазона - пустая строка
std::string field(const std::vector<std::string>& parts, int idx) {
    if (idx < 0 || idx >= static_cast<int>(parts.size())) return "";
    return parts[idx];
}

// Дополнительный метод: сколько полей не пустые
int count_filled(const std::vector<std::string>& parts) {
    int count = 0;
    for (const std::string& p : parts)
        if (!p.empty()) ++count;
    return count;
}

int main() {
    std::string line;
    std::cout << "CSV line: ";
    std::getline(std::cin, line);
    std::vector<std::string> parts = split_csv(line);
    for (int i = 0; i < static_cast<int>(parts.size()); ++i)
        std::cout << i << ": [" << field(parts, i) << "]\n";
    std::cout << "field(10): [" << field(parts, 10) << "]\n";
    std::cout << "Filled fields: " << count_filled(parts) << '\n';
}
