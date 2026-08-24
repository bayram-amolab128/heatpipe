#!/usr/bin/env python3
"""Print the axis-aligned bounds of an ASCII or binary STL file."""

import argparse
import struct
from pathlib import Path


def update_bounds(point, minimum, maximum):
    for axis, value in enumerate(point):
        minimum[axis] = min(minimum[axis], value)
        maximum[axis] = max(maximum[axis], value)


def binary_stl_bounds(path, triangle_count):
    minimum = [float("inf")] * 3
    maximum = [float("-inf")] * 3

    with path.open("rb") as stl:
        stl.seek(84)  # 80-byte header and 4-byte triangle count
        for _ in range(triangle_count):
            facet = stl.read(50)
            if len(facet) != 50:
                raise ValueError("The binary STL file is truncated")

            # Skip the normal (first three floats), then read three vertices.
            values = struct.unpack("<12fH", facet)
            for start in (3, 6, 9):
                update_bounds(values[start : start + 3], minimum, maximum)

    return minimum, maximum


def ascii_stl_bounds(path):
    minimum = [float("inf")] * 3
    maximum = [float("-inf")] * 3
    vertex_count = 0

    with path.open("r", encoding="utf-8", errors="ignore") as stl:
        for line in stl:
            fields = line.split()
            if fields and fields[0].lower() == "vertex" and len(fields) >= 4:
                point = tuple(float(value) for value in fields[1:4])
                update_bounds(point, minimum, maximum)
                vertex_count += 1

    if vertex_count == 0:
        raise ValueError("No vertices were found in the ASCII STL file")

    return minimum, maximum


def stl_bounds(path):
    file_size = path.stat().st_size

    with path.open("rb") as stl:
        header = stl.read(84)

    # A binary STL has an 80-byte header, a uint32 triangle count, and
    # exactly 50 bytes per triangle.
    if len(header) == 84:
        triangle_count = struct.unpack("<I", header[80:84])[0]
        if file_size == 84 + triangle_count * 50:
            if triangle_count == 0:
                raise ValueError("The STL file contains no triangles")
            return binary_stl_bounds(path, triangle_count)

    return ascii_stl_bounds(path)


def main():
    parser = argparse.ArgumentParser(
        description="Print minimum and maximum coordinates from an STL file."
    )
    parser.add_argument("stl_file", type=Path, help="path to an ASCII or binary STL")
    args = parser.parse_args()

    if not args.stl_file.is_file():
        parser.error(f"file not found: {args.stl_file}")

    try:
        minimum, maximum = stl_bounds(args.stl_file)
    except (OSError, ValueError, struct.error) as error:
        parser.error(str(error))

    print(f"File: {args.stl_file}")
    for axis, low, high in zip("XYZ", minimum, maximum):
        print(f"{axis}: min = {low:g}, max = {high:g}")


if __name__ == "__main__":
    main()
