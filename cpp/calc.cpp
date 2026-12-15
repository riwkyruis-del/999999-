// Compute the sum of all primes below a limit (a large number, ~6.4e15 for
// the default limit) and report how long the computation took.
//
// Build:  g++ -O2 -o calc calc.cpp
// Run:    ./calc [limit]        (default limit: 500000000, max: 2000000000)

#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <vector>

int main(int argc, char** argv) {
    const long long kDefaultLimit = 500000000LL;
    const long long kMaxLimit = 2000000000LL;

    long long limit = kDefaultLimit;
    if (argc > 1) {
        char* end = nullptr;
        limit = std::strtoll(argv[1], &end, 10);
        if (end == argv[1] || *end != '\0' || limit < 1 || limit > kMaxLimit) {
            std::fprintf(stderr, "usage: %s [limit]  (1 <= limit <= %lld)\n", argv[0], kMaxLimit);
            return 2;
        }
    }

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
