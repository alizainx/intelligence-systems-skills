#include <cstdio>
#include <memory>
#include <span>
#include <array>
static int live = 0;
struct Res { Res() { ++live; } ~Res() { --live; } };
static bool in_bounds(std::span<const int> s, std::size_t i) { return i < s.size(); }
int main() {
    { auto p = std::make_unique<Res>(); if (live != 1) return 1; }
    if (live != 0) return 2;
    std::array<int, 4> a{1, 2, 3, 4};
    std::span<const int> s{a};
    if (!in_bounds(s, 3) || in_bounds(s, 4)) return 3;
    std::puts("OK");
}
