#!/usr/bin/env python3
# Origin: M5 delegation leaf (delegator model qwen3-coder-next-80b,
# 2026-08-01, claude profile), adopted verbatim after deterministic
# verification on match + synthetic-mismatch fixtures. See mailbox 0186.
import json
import sys

def load_scan(filepath):
    with open(filepath, 'r') as f:
        data = json.load(f)
    # Index records by p
    records_by_p = {rec['p']: rec for rec in data['records']}
    return {
        'range': data['range'],
        'records_by_p': records_by_p,
        'per_level_counts': data['per_level_counts'],
        'total': data['total']
    }

def compare_scans(scan1, scan2):
    differences = []

    # Get all primes (p values)
    primes1 = set(scan1['records_by_p'].keys())
    primes2 = set(scan2['records_by_p'].keys())

    # Primes only in first
    only_in_1 = primes1 - primes2
    for p in sorted(only_in_1):
        differences.append(f"Prime {p} present in first file but not in second")

    # Primes only in second
    only_in_2 = primes2 - primes1
    for p in sorted(only_in_2):
        differences.append(f"Prime {p} present in second file but not in first")

    # Common primes
    common_primes = primes1 & primes2
    # Fields to compare
    fields = ['j', 'k', 'v_p', 'chi', 'leg3', 'v2_p_minus_chi']

    for p in sorted(common_primes):
        rec1 = scan1['records_by_p'][p]
        rec2 = scan2['records_by_p'][p]

        for field in fields:
            val1 = rec1.get(field)
            val2 = rec2.get(field)
            if val1 != val2:
                differences.append(f"Prime {p}, field '{field}': first={val1}, second={val2}")

        # Check for missing keys in either record (though schema should be same)
        keys1 = set(rec1.keys())
        keys2 = set(rec2.keys())
        for key in (keys1 - keys2):
            differences.append(f"Prime {p}, key '{key}' missing in second file")
        for key in (keys2 - keys1):
            differences.append(f"Prime {p}, key '{key}' missing in first file")

    # Compare per_level_counts
    counts1 = scan1['per_level_counts']
    counts2 = scan2['per_level_counts']
    all_levels = set(counts1.keys()) | set(counts2.keys())

    for level in sorted(all_levels):
        val1 = counts1.get(level)
        val2 = counts2.get(level)
        if val1 != val2:
            differences.append(f"Level '{level}' in per_level_counts: first={val1}, second={val2}")

    # Compare totals
    total1 = scan1['total']
    total2 = scan2['total']
    if total1 != total2:
        differences.append(f"Total count: first={total1}, second={total2}")

    # Compare range
    range1 = scan1['range']
    range2 = scan2['range']
    if range1 != range2:
        differences.append(f"Range: first={range1}, second={range2}")

    return differences

def main():
    if len(sys.argv) != 3:
        print("Usage: compare_scans.py <file1.json> <file2.json>")
        sys.exit(1)

    file1_path = sys.argv[1]
    file2_path = sys.argv[2]

    try:
        scan1 = load_scan(file1_path)
        scan2 = load_scan(file2_path)
    except Exception as e:
        print(f"Error loading files: {e}", file=sys.stderr)
        sys.exit(1)

    differences = compare_scans(scan1, scan2)

    if differences:
        print("=== DIFFERENCES ===")
        for diff in differences:
            print(diff)
        print(f"Total differences found: {len(differences)}")
        sys.exit(1)
    else:
        print("EXACT MATCH")
        sys.exit(0)

if __name__ == '__main__':
    main()
