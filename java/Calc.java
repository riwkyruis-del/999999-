// Compute the sum of all primes below 1,000,000,000 (a large number, ~2.47e16)
// and report how long the computation took.
//
// Build:  javac Calc.java
// Run:    java Calc

public class Calc {
    public static void main(String[] args) {
        long limit = 1_000_000_000;

        boolean[] isPrime = new boolean[(int) limit + 1];
        for (int i = 0; i < isPrime.length; i++) {
            isPrime[i] = true;
        }
        isPrime[0] = false;
        isPrime[1] = false;

        long start = System.nanoTime();

        for (long i = 2; i * i <= limit; i++) {
            if (isPrime[(int) i]) {
                for (long j = i * i; j <= limit; j += i) {
                    isPrime[(int) j] = false;
                }
            }
        }

        long total = 0;
        for (long i = 2; i <= limit; i++) {
            if (isPrime[(int) i]) {
                total += i;
            }
        }

        long end = System.nanoTime();
        double elapsed = (end - start) / 1_000_000_000.0;

        System.out.println("Language: Java");
        System.out.println("Sum of primes below " + limit + ": " + total);
        System.out.printf("Time: %.6f seconds%n", elapsed);
    }
}
