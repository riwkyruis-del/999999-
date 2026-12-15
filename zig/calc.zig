// Compute the sum of all primes below a limit (a large number, ~6.4e15 for
// the default limit) and report how long the computation took.
//
// Build:  zig build-exe zig/calc.zig -OReleaseFast -femit-bin=calc
// Run:    ./calc [limit]        (default limit: 500000000, max: 2000000000)
//
// Written for Zig 0.17.x (std.Io API).

const std = @import("std");
const Io = std.Io;

const DEFAULT_LIMIT: u64 = 500_000_000;
const MAX_LIMIT: u64 = 2_000_000_000;

fn usage() void {
    std.debug.print("usage: calc [limit]  (1 <= limit <= {d})\n", .{MAX_LIMIT});
}

pub fn main(init: std.process.Init) !void {
    const io = init.io;
    const arena = init.arena.allocator();

    var stdout_buffer: [0x100]u8 = undefined;
    var stdout_writer = Io.File.stdout().writer(io, &stdout_buffer);
    const stdout = &stdout_writer.interface;

    const args = try init.minimal.args.toSlice(arena);

    var limit: u64 = DEFAULT_LIMIT;
    if (args.len > 1) {
        limit = std.fmt.parseUnsigned(u64, args[1], 10) catch {
            usage();
            std.process.exit(2);
        };
        if (limit < 1 or limit > MAX_LIMIT) {
            usage();
            std.process.exit(2);
        }
    }

    const start = Io.Clock.awake.now(io).nanoseconds;

    const is_prime = try arena.alloc(bool, limit + 1);
    @memset(is_prime, true);
    is_prime[0] = false;
    is_prime[1] = false;

    var i: u64 = 2;
    while (i * i <= limit) : (i += 1) {
        if (is_prime[i]) {
            var j: u64 = i * i;
            while (j <= limit) : (j += i) {
                is_prime[j] = false;
            }
        }
    }

    var total: u64 = 0;
    var k: u64 = 2;
    while (k <= limit) : (k += 1) {
        if (is_prime[k]) {
            total += k;
        }
    }

    const end = Io.Clock.awake.now(io).nanoseconds;
    const elapsed_ns = end - start;
    const elapsed: f64 = @as(f64, @floatFromInt(elapsed_ns)) / 1e9;

    try stdout.print("Language: Zig\n", .{});
    try stdout.print("Sum of primes below {d}: {d}\n", .{ limit, total });
    try stdout.print("Time: {d:.6} seconds\n", .{elapsed});
    try stdout.flush();
}
