// Читает целые числа из stdin, сортирует и печатает в stdout
#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::vector<long long> v;
    for (long long x; std::cin >> x;) v.push_back(x);
    std::sort(v.begin(), v.end());
    for (long long x : v) std::cout << x << '\n';
}
