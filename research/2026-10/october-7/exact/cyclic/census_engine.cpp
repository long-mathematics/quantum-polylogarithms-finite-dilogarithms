// Exact exhaustive residual-pentagon filter.  No characteristic-zero lifting
// is inferred by this program.  The Python front end constructs and certifies
// the finite field and the full affine Fourier solution space.
#include <cstdint>
#include <iostream>
#include <vector>

using V = std::uint64_t;
int degree;
V polynomial, top;
std::vector<V> exponent_table;
std::vector<int> logarithm_table;

V polynomial_multiply(V a, V b) {
    V result = 0;
    while (b) {
        if (b & 1) result ^= a;
        b >>= 1;
        a <<= 1;
        if (a & top) a ^= polynomial;
    }
    return result;
}

V multiply(V a, V b) {
    if (!a || !b) return 0;
    if (!logarithm_table.empty())
        return exponent_table[logarithm_table[a] + logarithm_table[b]];
    return polynomial_multiply(a, b);
}

int main() {
    int n, dimension;
    V generator, lambda, zero_value;
    if (!(std::cin >> n >> degree >> polynomial >> generator
          >> lambda >> zero_value >> dimension)) return 3;
    if (n < 5 || n % 2 == 0 || degree < 2 || degree >= 63
        || dimension < 0 || dimension >= 63) return 4;
    top = V(1) << degree;

    // Tables accelerate small fields.  Larger fields use polynomial arithmetic.
    if (degree <= 16) {
        logarithm_table.assign(top, -1);
        exponent_table.resize(2 * (top - 1));
        V x = 1;
        for (V i = 0; i < top - 1; ++i) {
            if (logarithm_table[x] >= 0) return 2;
            exponent_table[i] = x;
            logarithm_table[x] = static_cast<int>(i);
            x = polynomial_multiply(x, generator);
        }
        if (x != 1) return 2;
        for (V i = top - 1; i < 2 * (top - 1); ++i)
            exponent_table[i] = exponent_table[i - (top - 1)];
    }

    std::vector<V> q(n), q_inverse(n), vector(n);
    std::vector<int> negative(n);
    std::vector<std::vector<int>> subtract(n, std::vector<int>(n));
    std::vector<std::vector<V>> character(n, std::vector<V>(n));
    std::vector<std::vector<V>> basis(dimension, std::vector<V>(n));
    for (auto &x : q) std::cin >> x;
    for (auto &x : q_inverse) std::cin >> x;
    for (auto &x : negative) std::cin >> x;
    for (auto &row : subtract) for (auto &x : row) std::cin >> x;
    for (auto &row : character) for (auto &x : row) std::cin >> x;
    for (auto &x : vector) std::cin >> x;
    for (auto &row : basis) for (auto &x : row) std::cin >> x;
    if (!std::cin) return 3;

    const V total = V(1) << dimension;
    const V constant = multiply(lambda, zero_value);
    V reflection_count = 0;
    std::vector<std::vector<V>> points;
    for (V index = 0; index < total; ++index) {
        // Binary reflected Gray order visits every affine vector exactly once.
        if (index) {
            const int bit = __builtin_ctzll(index);
            for (int i = 0; i < n; ++i) vector[i] ^= basis[bit][i];
        }
        bool valid = true;
        for (int i = 1; i < n; ++i) {
            if (multiply(vector[i], vector[negative[i]]) != q_inverse[i]) {
                valid = false;
                break;
            }
        }
        if (!valid) continue;
        ++reflection_count;
        for (int x = 0; x < n && valid; ++x) {
            for (int y = 0; y < n && valid; ++y) {
                V sum = constant;
                for (int t = 0; t < n; ++t)
                    sum ^= multiply(q[t], multiply(vector[subtract[x][t]],
                           multiply(vector[t], vector[subtract[y][t]])));
                if (sum != multiply(character[x][y], multiply(vector[x], vector[y])))
                    valid = false;
            }
        }
        if (valid) points.push_back(vector);
    }
    std::cout << "{\"reflection\":" << reflection_count
              << ",\"count\":" << points.size() << ",\"points\":[";
    bool first = true;
    for (const auto &point : points) {
        if (!first) std::cout << ',';
        first = false;
        std::cout << '[';
        for (int i = 0; i < n; ++i) {
            if (i) std::cout << ',';
            std::cout << point[i];
        }
        std::cout << ']';
    }
    std::cout << "]}";
    return 0;
}
