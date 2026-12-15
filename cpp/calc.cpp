// Compute the sum of all primes below 1,000,000,000 (a large number, ~2.47e16)
// and report how long the computation took.
//
// Build:  g++ -O2 -o calc calc.cpp
// Run:    ./calc

#include <chrono>
#include <cstdio>
#include <vector>

int main() {
    const long long limit = 1000000000;

    auto start = std::chrono::high_resolution_clock::now();

    std::vector<bool> is_prime(limit + 1, true);
    is_prime[0] = is_prime[1] = false;
    for (long long i = 2; i * i <= limit; ++i) {
        if (is_prime[i]) {
            for (long long j = i * i; j <= limit; j += i) {
                is_prime[j] = false;
            }
        }
    }

    long long total = 0;
    for (long long i = 2; i <= limit; ++i) {
        if (is_prime[i]) {
            total += i;
        }
    }

    auto end = std::chrono::high_resolution_clock::now();
    double elapsed = std::chrono::duration<double>(end - start).count();

    std::printf("Language: C++\n");
    std::printf("Sum of primes below %lld: %lld\n", limit, total);
    std::printf("Time: %.6f seconds\n", elapsed);
    return 0;
}
