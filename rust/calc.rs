// Compute the sum of all primes below 500,000,000 (a large number, ~6.4e15)
// and report how long the computation took.
//
// Build:  rustc -O calc.rs -o calc
// Run:    ./calc

use std::time::Instant;

fn main() {
    let limit: u64 = 500_000_000;

    let start = Instant::now();

    let mut is_prime = vec![true; (limit + 1) as usize];
    is_prime[0] = false;
    is_prime[1] = false;
    let sqrt_limit = (limit as f64).sqrt() as u64;
    for i in 2..=sqrt_limit {
        if is_prime[i as usize] {
            let mut j = i * i;
            while j <= limit {
                is_prime[j as usize] = false;
                j += i;
            }
        }
    }

    let mut total: u64 = 0;
    for i in 2..=limit {
        if is_prime[i as usize] {
            total += i;
        }
    }

    let elapsed = start.elapsed();

    println!("Language: Rust");
    println!("Sum of primes below {}: {}", limit, total);
    println!("Time: {:.6} seconds", elapsed.as_secs_f64());
}
