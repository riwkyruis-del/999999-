// Compute the sum of all primes below a limit (a large number, ~6.4e15 for
// the default limit) and report how long the computation took.
//
// Run:  go run calc.go [limit]        (default limit: 500000000, max: 2000000000)

package main

import (
	"fmt"
	"os"
	"strconv"
	"time"
)

const (
	defaultLimit int64 = 500_000_000
	maxLimit     int64 = 2_000_000_000
)

func parseLimit() int64 {
	if len(os.Args) <= 1 {
		return defaultLimit
	}
	limit, err := strconv.ParseInt(os.Args[1], 10, 64)
	if err != nil || limit < 1 || limit > maxLimit {
		fmt.Fprintf(os.Stderr, "usage: %s [limit]  (1 <= limit <= %d)\n", os.Args[0], maxLimit)
		os.Exit(2)
	}
	return limit
}

func main() {
	limit := parseLimit()

	start := time.Now()

	isPrime := make([]bool, limit+1)
	for i := range isPrime {
		isPrime[i] = true
	}
	isPrime[0], isPrime[1] = false, false

	for i := int64(2); i*i <= limit; i++ {
		if isPrime[i] {
			for j := i * i; j <= limit; j += i {
				isPrime[j] = false
			}
		}
	}

	var total int64 = 0
	for i := int64(2); i <= limit; i++ {
		if isPrime[i] {
			total += i
		}
	}

	elapsed := time.Since(start)

	fmt.Println("Language: Go")
	fmt.Printf("Sum of primes below %d: %d\n", limit, total)
	fmt.Printf("Time: %.6f seconds\n", elapsed.Seconds())
}
