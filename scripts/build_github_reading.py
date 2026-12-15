"""Build short GitHub reading pages from the four authoritative R²D sources.

Run with Python 3.9+ from any directory. Pass --check to verify the files
without writing. Quarto and the retrieval corpus use the original sources.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READING = ROOT / "github-reading"
# The first marker for each Part follows the authority statement.
# Keep a margin below the observed GitHub cutoff at about 500 expressions.
SECTIONS = {
    "i": [
        ("## Contents", "Contents and §§1–3.5"),
        ("### 3.6 ", "§§3.6–7"),
        ("## Appendix A:", "Appendix A · Notation and definitions"),
        ("### A.2 ", "Appendix A · Axioms through corollaries"),
        ("## Appendix B:", "Appendix B · Worked coin example"),
        ("## Appendix C:", "Appendix C · Symbol summary"),
    ],
    "ii": [
        ("## Preface", "Preface and Chapters 1–3"),
        ("## Chapter 4 ", "Chapters 4–6"),
        ("## Chapter 7 ", "Chapters 7–9"),
        ("## Chapter 10 ", "Chapters 10–12"),
        ("## Chapter 13 ", "Chapters 13–16"),
    ],
    "iii": [
        ("## Preface", "Preface and Chapters 1–4"),
        ("## Chapter 5 ", "Chapters 5–8"),
        ("## Chapter 9 ", "Chapters 9–11"),
    ],
    "iv": [
        ("## Preface", "Preface and Chapters 1–2"),
        ("## Chapter 3 ", "Chapters 3–4"),
        ("## Chapter 5 ", "Chapter 5"),
        ("## Chapter 6 ", "Chapters 6–7"),
        ("## Chapter 8 ", "Chapters 8–9"),
        ("## Chapter 10 ", "Chapters 10–11 and conclusion"),
    ],
}


def build():
    index = [
        "# R²D Canon · GitHub reading edition",
        "",
        "**[We've been counting backward](../introduction/we-got-counting-backward.md)** · [Listen to the duet and explore the spectrum](https://r2dscience.github.io/r2d-canon-publication/introduction/) · [PDF](https://r2dscience.github.io/r2d-canon-publication/introduction/We-Got-Counting-Backward.pdf)",
        "",
        "GitHub can stop rendering equations in long Markdown files. These shorter pages reproduce the text of Parts I–IV in order. Each Part links to its authoritative source.",
    ]
    pages = []
    for part, entries in SECTIONS.items():
        label = "Part " + part.upper()
        path = "canon/part-" + part + ".md"
        source = (ROOT / path).read_text(encoding="utf-8")
        title = next(line for line in source.splitlines() if line.startswith("title:"))
        title = title.split(" — ", 1)[1].rstrip("\"'")
        index += ["", "## " + label, "", f"**{title}** · [Full source](../{path})", ""]
        cuts = []
        for marker, _ in entries:
            if source.count("\n" + marker) != 1:
                raise ValueError(f"Check section boundary {marker} in {path}")
            cuts.append(source.index("\n" + marker) + 1)
        cuts.append(len(source))
        if cuts != sorted(cuts) or cuts[0] != source.index("\n## ") + 1:
            raise ValueError(f"Check chapter order in {path}")
        pieces = []
        for i, (_, name) in enumerate(entries):
            filename = f"part-{part}-{i+1:02}.md"
            body = source[cuts[i]:cuts[i+1]]
            pieces.append(body)
            count = len(re.findall(r"\$\$[^$]+\$\$|\$[^$\n]+\$",body))
            if count > 450:
                raise ValueError(f"Split {filename} at a heading before publishing")
            index.append(f"- [{name}]({filename})")
            pages.append((filename, label, name, body, path, part))
        if "".join(pieces) != source[cuts[0]:]:
            raise ValueError(f"Content mismatch in {path}")
    yield "README.md", "\n".join(index) + "\n"
    for i, (filename, label, name, body, path, part) in enumerate(pages):
        nav = []
        if i:
            nav.append(f"[← Previous]({pages[i-1][0]})")
        nav.extend([f"[Contents](README.md#part-{part})", f"[Full source](../{path})"])
        if i+1 < len(pages):
            nav.append(f"[Next →]({pages[i+1][0]})")
        nav = " · ".join(nav)
        header = f"# R²D Canon · {label} · {name}\n\n{nav}\n\n"
        yield filename, header + body + "\n\n---\n\n" + nav + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for filename, text in build():
        dest = READING / filename
        if args.check:
            if not dest.is_file() or dest.read_text(encoding="utf-8") != text:
                raise SystemExit("Rebuild " + str(dest))
        else:
            READING.mkdir(exist_ok=True)
            dest.write_text(text, encoding="utf-8")
