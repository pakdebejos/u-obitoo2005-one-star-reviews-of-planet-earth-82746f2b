"""One-Star Reviews of Planet Earth: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'One-Star Reviews of Planet Earth' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 99 UTF-8 characters, inside the 1-159 gate.
"""
import os

LINE = 'One star. Gravity works fine, but whoever designed knees clearly never tested them past age thirty.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
