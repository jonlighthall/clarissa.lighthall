"""Write the unannotated edition to stdout, retaining original page markers."""

import re
import sys

from find_parallels import source_text, without_notes


def plain_line(line):
    """Handle the edition's limited TeX vocabulary and flag any new commands."""
    line = re.sub(r"\\(title|author|date|section\*|textsc|textit)\{([^{}]*)\}", r"\2", line)
    line = re.sub(r"\\\\(?:\[1em\])?", "", line)
    line = re.sub(r"\\(noindent|par|smallskip|qquad)\b", "", line)
    line = line.replace(r"\pounds{}", "£").replace(r"\$", "$").replace(r"\ ", " ")
    line = line.replace("{}", "").replace("~", " ").replace("---", "—")
    line = line.replace("``", "“").replace("''", "”").replace("`", "‘")
    if any(char in line for char in "\\{}"):
        raise ValueError(f"Unrecognized markup: {line}")
    return " ".join(line.split())


def export():
    source = without_notes(source_text(), doubtful="[?]")
    # Only the imprint precedes the editorial material on the title page.
    title, rest = source.split(r"\ifannotated", 1)
    lines = ["[PAGE 1]"]
    for line in title.splitlines():
        if line.strip() and "%% PAGE 1" not in line and r"\maketitle" not in line:
            lines.append(plain_line(line))
    lines.append("\n[Working transcription. [?] marks a doubtful reading.]")
    _, narrative = re.split(r"(?=^\\markpage%%\s*PAGE 2\b)", rest, maxsplit=1, flags=re.M)
    for raw in narrative.splitlines():
        marker = re.search(r"%%\s*PAGE (\d+)", raw)
        if marker:
            lines.append(f"\n[PAGE {marker[1]}]")
            continue
        line = raw.partition("%")[0].strip()
        if line.startswith((r"\setlength", r"\begin{", r"\end{")) or raw.startswith("%"):
            continue
        lines.append(plain_line(line))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


if __name__ == "__main__":
    sys.stdout.buffer.write(export().encode("utf-8"))
