#!/usr/bin/env python3
"""progress - Progress bar for piped data. Zero deps."""
import sys, time
def main():
    total = int(sys.argv[1]) if len(sys.argv) > 1 else None
    count, start = 0, time.time()
    for line in sys.stdin:
        sys.stdout.write(line)
        count += 1
        elapsed = time.time() - start
        rate = count / elapsed if elapsed > 0 else 0
        if total:
            pct = count / total * 100
            bar = "█" * int(pct/2) + "░" * (50 - int(pct/2))
            sys.stderr.write(f"\r{bar} {pct:.0f}% {count}/{total} [{rate:.0f}/s]")
        else:
            sys.stderr.write(f"\r{count} lines [{rate:.0f}/s]")
    sys.stderr.write("\n")
if __name__ == "__main__": main()
