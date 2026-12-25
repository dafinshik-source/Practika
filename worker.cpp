// Обработчик: читает tasks.txt, дописывает ответы в answers.txt (номер результат)
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
int main() {
    std::ifstream in("tasks.txt");
    if (!in) { std::cout << "Нет файла tasks.txt\n"; return 1; }
    std::ofstream out("answers.txt", std::ios::app);
    out << std::setprecision(10);
    std::string line;
    int id = 0;
    while (std::getline(in, line)) {
        ++id;
        std::istringstream ss(line);
        std::string op;
        double a, b;
        out << id << ' ';
        if (!(ss >> op >> a >> b)) out << "ERROR\n";
        else if (op == "add") out << a + b << '\n';
        else if (op == "sub") out << a - b << '\n';
        else if (op == "mul") out << a * b << '\n';
        else if (op == "div" && b != 0) out << a / b << '\n';
        else out << "ERROR\n";
    }
    std::cout << "Обработано заданий: " << id << "\n";
}
