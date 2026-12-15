// Compute the sum of all primes below a limit (a large number, ~6.4e15 for
// the default limit) and report how long the computation took.
//
// Build:  javac Calc.java
// Run:    java Calc [limit]        (default limit: 500000000, max: 2000000000)

public class Calc {
    private static final long DEFAULT_LIMIT = 500_000_000L;
    private static final long MAX_LIMIT = 2_000_000_000L;

    private static long parseLimit(String[] args) {
        if (args.length == 0) {
            return DEFAULT_LIMIT;
        }
        try {
            long limit = Long.parseLong(args[0]);
            if (limit >= 1 && limit <= MAX_LIMIT) {
                return limit;
            }
        } catch (NumberFormatException ignored) {
            // Fall through to the usage error below.
        }
        System.err.println("usage: java Calc [limit]  (1 <= limit <= " + MAX_LIMIT + ")");
        System.exit(2);
        return 0;
    }

    public static void main(String[] args) {
        long limit = parseLimit(args);

        // Start the timer before allocating the sieve, like the other languages do.
        long start = System.nanoTime();

        boolean[] isPrime = new boolean[(int) limit + 1];
        for (int i = 0; i < isPrime.length; i++) {
            isPrime[i] = true;
        }
        isPrime[0] = false;
        isPrime[1] = false;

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
