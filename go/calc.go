// Compute the sum of all primes below 1,000,000,000 (a large number, ~2.47e16)
// and report how long the computation took.
//
// Run:  go run calc.go

package main

import (
	"fmt"
	"time"
)

func main() {
	limit := int64(1_000_000_000)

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
