// Compute the sum of all primes below 1,000,000,000 (a large number, ~2.47e16)
// and report how long the computation took.
//
// Build:  zig build-exe calc.zig -O ReleaseFast -o calc
// Run:    ./calc

const std = @import("std");

pub fn main() !void {
    const limit: usize = 1_000_000_000;

    var gpa = std.heap.GeneralPurposeAllocator(.{}){};
    const allocator = gpa.allocator();

    const start = std.time.nanoTimestamp();

    const is_prime = try allocator.alloc(bool, limit + 1);
    defer allocator.free(is_prime);
    @memset(is_prime, true);
    is_prime[0] = false;
    is_prime[1] = false;

    var i: usize = 2;
    while (i * i <= limit) : (i += 1) {
        if (is_prime[i]) {
            var j = i * i;
            while (j <= limit) : (j += i) {
                is_prime[j] = false;
            }
        }
    }

    var total: usize = 0;
    var k: usize = 2;
    while (k <= limit) : (k += 1) {
        if (is_prime[k]) {
            total += k;
        }
    }

    const end = std.time.nanoTimestamp();
    const elapsed = @as(f64, @floatFromInt(end - start)) / 1e9;

    const stdout = std.io.getStdOut().writer();
    try stdout.print("Language: Zig\n", .{});
    try stdout.print("Sum of primes below {}: {}\n", .{ limit, total });
    try stdout.print("Time: {d:.6} seconds\n", .{elapsed});
}
