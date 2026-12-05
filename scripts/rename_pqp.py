#!/usr/bin/env python3
"""
rename_pqp.py
Renames IGNOU Previous Question Paper (PQP) PDFs to the standard
'<COURSE>_<June|Dec>_<YYYY>.pdf' format by extracting exam session metadata
from each PDF's first page.
"""

import argparse
import os
import re
import subprocess
import sys

SESSION_PATTERN = re.compile(
    r"(?:Term-End\s+Examination\s+)?(June|Dec(?:ember)?)\s*[^\w\n]{0,3}\s*((?:19|20)\d{2})\b",
    re.IGNORECASE,
)
TEE_CONTEXT_PATTERN = re.compile(
    r"Term-End\s+Examination\s+.*?(June|Dec(?:ember)?)\s*[^\w\n]{0,3}\s*((?:19|20)\d{2})\b",
    re.IGNORECASE | re.DOTALL,
)
COURSE_CODE_PATTERN = re.compile(r"\b([A-Z]{2,4})[\s–-]+(\d{3})\b")
STANDARD_NAME_PATTERN = re.compile(
    r"^([A-Z0-9-]+)_(June|Dec)_(\d{4})(?:_Set-(\d+))?\.pdf$",
    re.IGNORECASE,
)


def extract_first_page_text(pdf_path):
    """Extracts text from the first two pages of a PDF using pdftotext."""
    res = subprocess.run(
        ["pdftotext", "-f", "1", "-l", "2", pdf_path, "-"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"pdftotext failed for {pdf_path}: {res.stderr.strip()}")
    return res.stdout


def parse_session_from_text(text):
    """Extracts (month_label, year) from PDF text, returning ('June'|'Dec', int) or None."""
    match = TEE_CONTEXT_PATTERN.search(text) or SESSION_PATTERN.search(text)
    if not match:
        return None
    month_raw, year_str = match.group(1).lower(), match.group(2)
    month_label = "June" if month_raw.startswith("jun") else "Dec"
    return month_label, int(year_str)


def parse_course_code(text, fallback_dir):
    """Extracts normalized course code like 'MCS-207' from PDF text or directory path."""
    match = COURSE_CODE_PATTERN.search(text)
    if match:
        return f"{match.group(1).upper()}-{match.group(2)}"

    parent = os.path.basename(os.path.dirname(os.path.abspath(fallback_dir)))
    dir_match = re.match(r"^([a-zA-Z]+)(\d+)$", parent)
    if dir_match:
        return f"{dir_match.group(1).upper()}-{dir_match.group(2)}"
    return None


def session_sort_key(session):
    """Returns a chronological sort key (year, month_num, set_num)."""
    month_label, year, set_num = session
    month_num = 6 if month_label == "June" else 12
    return (year, month_num, set_num)


def rename_pqps(input_dir, course_code=None, dry_run=False):
    if not os.path.isdir(input_dir):
        print(f"Error: Directory not found: {input_dir}", file=sys.stderr)
        sys.exit(1)

    has_pdftotext = subprocess.run(["which", "pdftotext"], capture_output=True).returncode == 0
    if not has_pdftotext:
        print("Error: 'pdftotext' is required but not found in PATH.", file=sys.stderr)
        sys.exit(1)

    entries = []
    for fname in sorted(os.listdir(input_dir)):
        fpath = os.path.join(input_dir, fname)
        if not fname.lower().endswith(".pdf") or os.path.islink(fpath):
            continue
        if "combined" in fname.lower() or "all_papers" in fname.lower():
            continue

        text = extract_first_page_text(fpath)
        session = parse_session_from_text(text)
        if not session:
            print(f"Warning: Could not detect exam session in '{fname}', skipping.", file=sys.stderr)
            continue

        code = course_code or parse_course_code(text, input_dir)
        if not code:
            print(f"Warning: Could not detect course code for '{fname}', skipping.", file=sys.stderr)
            continue

        entries.append((fpath, fname, code, session[0], session[1]))

    if not entries:
        print(f"No PQP PDFs to process in {input_dir}.")
        return

    # Group by (code, month, year) to handle multiple sets cleanly
    grouped = {}
    for item in entries:
        _, _, code, month_label, year = item
        grouped.setdefault((code, month_label, year), []).append(item)

    plan = []
    for (code, month_label, year), items in grouped.items():
        if len(items) == 1:
            fpath, fname, _, _, _ = items[0]
            target_name = f"{code}_{month_label}_{year}.pdf"
            plan.append((fpath, fname, target_name, (month_label, year, 1)))
        else:
            items.sort(key=lambda x: x[1])
            for idx, (fpath, fname, _, _, _) in enumerate(items, 1):
                target_name = f"{code}_{month_label}_{year}_Set-{idx}.pdf"
                plan.append((fpath, fname, target_name, (month_label, year, idx)))

    plan.sort(key=lambda x: session_sort_key(x[3]))

    # Two-phase rename via temp names avoids collisions when swapping/renaming in place
    pending = []
    for src_path, src_name, dst_name, sess in plan:
        dst_path = os.path.join(input_dir, dst_name)
        status = "unchanged" if src_name == dst_name else "rename"
        print(f"  [{sess[0]:4s} {sess[1]}] {src_name:24s} -> {dst_name}")
        if status == "rename":
            pending.append((src_path, dst_path))

    if dry_run:
        print(f"\nDry run complete: {len(pending)} file(s) would be renamed.")
        return

    temp_moves = []
    for idx, (src_path, dst_path) in enumerate(pending):
        tmp_path = os.path.join(input_dir, f".__rename_tmp_{idx}_{os.getpid()}.pdf")
        os.rename(src_path, tmp_path)
        temp_moves.append((tmp_path, dst_path))

    for tmp_path, dst_path in temp_moves:
        os.rename(tmp_path, dst_path)

    print(f"\nDone: {len(pending)} file(s) renamed, {len(plan) - len(pending)} unchanged.")


def main():
    parser = argparse.ArgumentParser(
        description="Rename IGNOU PQP PDFs to '<COURSE>_<June|Dec>_<YYYY>.pdf' using PDF content."
    )
    parser.add_argument(
        "--dir",
        required=True,
        help="Directory containing PQP PDFs (e.g., bca_new/mcs207/pqp)",
    )
    parser.add_argument(
        "--code",
        default=None,
        help="Override course code prefix (e.g., MCS-207). Auto-detected if omitted.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview renames without modifying files.",
    )

    args = parser.parse_args()
    rename_pqps(args.dir, args.code, args.dry_run)


if __name__ == "__main__":
    main()
