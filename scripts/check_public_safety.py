#!/usr/bin/env python3
"""Standalone public-safety and zero-binary validator for whitebox-open."""

from __future__ import annotations

import re
import sys
from pathlib import Path

OPEN_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    ".gitignore",
    "README.md",
    "DATA_SOURCES_INDEX.md",
    "COMPLIANT_ASSETS.md",
    "PUBLISHING_RULES.md",
    "scripts/check_public_safety.py",
]

BINARY_EXTENSIONS = {
    ".mp4", ".mov", ".mkv", ".webm",
    ".jpg", ".jpeg", ".png", ".webp", ".gif",
    ".wav", ".mp3", ".flac", ".ogg", ".m4a", ".aac",
    ".pdf", ".zip", ".7z", ".tar", ".gz",
    ".exe", ".dll", ".pyc",
}


def build_secret_patterns() -> list[tuple[str, re.Pattern[str]]]:
    """Build sensitive-pattern matchers without literal self-matching tokens."""
    totp_prefix = "otpauth" + "://"
    priv_hdr = r"-{5}BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-{5}"
    local_cdp = r"127\.0\.0\.1:(?:" + "9222|9223)"
    return [
        ("aws_access_key", re.compile(r"\b" + "AKIA" + r"[0-9A-Z]{16}\b")),
        ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
        ("github_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
        ("openai_or_anthropic_key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}\b")),
        ("google_api_key", re.compile(r"\b" + "AIza" + r"[0-9A-Za-z_-]{35}\b")),
        ("private_key_block", re.compile(priv_hdr)),
        ("jwt_token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
        ("totp_uri", re.compile(re.escape(totp_prefix), re.IGNORECASE)),
        (
            "credential_assignment",
            re.compile(
                r"(?i)\b(?:password|passwd|api_key|apikey|secret_key|access_token|refresh_token|"
                r"auth_token|session_cookie|cookie|totp_secret|mnemonic)\s*[:=]\s*[\"']?[A-Za-z0-9/+=._-]{8,}"
            ),
        ),
        ("windows_local_path", re.compile(r"(?<![A-Za-z0-9_])[C-Zc-z]:\\[^\s\"'`]+")),
        ("local_cdp_port", re.compile(local_cdp)),
        (
            "non_example_email",
            re.compile(r"[A-Za-z0-9._%+-]+@(?!example\.(?:com|org|net)\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
        ),
        ("cn_mobile_number", re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")),
    ]


def build_qr_code_pattern() -> re.Pattern[str]:
    terms = ["qr" + "code", "qr-" + "code", "Qr" + "Code"]
    return re.compile("|".join(re.escape(t) for t in terms), re.IGNORECASE)


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        fpath = OPEN_ROOT / rel
        if not fpath.is_file() or fpath.stat().st_size == 0:
            errors.append(f"Missing or empty required file: {rel}")

    secret_patterns = build_secret_patterns()
    qr_code_re = build_qr_code_pattern()
    checked_files = 0
    webp_count = 0
    binary_count = 0
    secret_hits = 0

    for path in sorted(OPEN_ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel_str = path.relative_to(OPEN_ROOT).as_posix()
        if "__pycache__/" in rel_str or rel_str.startswith(".git/"):
            continue

        checked_files += 1
        ext = path.suffix.lower()

        if ext == ".webp":
            webp_count += 1
            errors.append(f"Forbidden .webp file: {rel_str}")

        try:
            raw = path.read_bytes()
        except OSError as exc:
            errors.append(f"Cannot read {rel_str}: {exc}")
            continue

        if len(raw) >= 12 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
            webp_count += 1
            errors.append(f"Forbidden RIFF/WEBP magic header in: {rel_str}")

        if ext in BINARY_EXTENSIONS:
            binary_count += 1
            errors.append(f"Forbidden binary file in public repo: {rel_str}")
            continue

        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"Invalid UTF-8 encoding in {rel_str}: {exc}")
            continue

        for label, pat in secret_patterns:
            m = pat.search(text)
            if m:
                secret_hits += 1
                errors.append(f"Sensitive pattern '{label}' detected in {rel_str}")

        if ext in {".py", ".js", ".mjs", ".ts", ".html"}:
            if qr_code_re.search(text):
                errors.append(f"Forbidden QR code reference in code file: {rel_str}")

    if errors:
        print(f"FAIL ({len(errors)} error{'s' if len(errors) != 1 else ''}):", file=sys.stderr)
        for idx, err in enumerate(errors, 1):
            print(f"  {idx}. {err}", file=sys.stderr)
        return 1

    print(
        f"PASS: whitebox-open public_safety=ok | files={checked_files} | "
        f"binaries={binary_count} | webp={webp_count} | secrets={secret_hits}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
