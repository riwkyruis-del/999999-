// Compute the sum of all primes below a limit (a large number, ~6.4e15 for
// the default limit) and report how long the computation took.
//
// Build:  rustc -O calc.rs -o calc
// Run:    ./calc [limit]        (default limit: 500000000, max: 2000000000)

use std::env;
use std::process;
use std::time::Instant;

const DEFAULT_LIMIT: u64 = 500_000_000;
const MAX_LIMIT: u64 = 2_000_000_000;

fn parse_limit() -> u64 {
    let args: Vec<String> = env::args().collect();
    if args.len() <= 1 {
        return DEFAULT_LIMIT;
    }
    match args[1].parse::<u64>() {
        Ok(limit) if (1..=MAX_LIMIT).contains(&limit) => limit,
        _ => {
            eprintln!("usage: {} [limit]  (1 <= limit <= {})", args[0], MAX_LIMIT);
            process::exit(2);
        }
    }
}

fn main() {
    let limit = parse_limit();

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
