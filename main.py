#!/usr/bin/env python3
"""
cat-knocked-it-over — writes the entry text to /output/entry.txt.

Output contract (confirmed in kit/RULES.txt and competition.yaml):
  - Writes ONE line of text (1-280 characters) to <OUTPUT_DIR>/entry.txt
  - Honors env OUTPUT_DIR if set; else defaults to /output
  - Validates constraints before writing: non-empty, <=280 chars, no newlines
  - Creates output directory if needed
  - Python standard library only, deterministic
"""

import os
import sys

# Revision 2 winner: N1 (89 chars, concrete cat action + label literalism twist)
# Replaces previous abstract "natural selection" framing after external review identified
# vague specificity, human-professor voice, and delayed punch as critical weaknesses.
# New line delivers an immediate three-beat joke: swatted vase, "handle with care" label,
# and deadpan exculpation ("I don't have hands") in an authentically unrepentant cat voice.
ENTRY_TEXT = "I swatted your vase off the table. The label said 'handle with care.' I don't have hands."


def validate(text: str) -> None:
    """Validate that text meets all gate requirements."""
    if not text or not text.strip():
        raise ValueError("Entry text is empty or whitespace-only")
    if len(text) > 280:
        raise ValueError(f"Entry text exceeds 280 characters ({len(text)})")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line (no newlines)")


# Validate at module level so any corruption is caught before main() runs
validate(ENTRY_TEXT)


def main() -> int:
    # Determine output directory: honor OUTPUT_DIR env var, else default to /output
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

    try:
        # Re-validate inside main as belt-and-suspenders (module-level already ran)
        validate(ENTRY_TEXT)

        # Create output directory if it doesn't exist (mode 0755 per grader rules)
        os.makedirs(output_dir, mode=0o755, exist_ok=True)

        # Write entry.txt with mode 0644 (readable by any user per grader rules)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

        # Ensure file permissions are world-readable (grader requirement)
        os.chmod(output_path, 0o644)

        print(f"Wrote {len(ENTRY_TEXT)} chars to {output_path}", file=sys.stderr)
        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
