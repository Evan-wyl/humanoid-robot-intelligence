"""Check the Markdown catalog locally, optionally comparing titles with arXiv."""
import argparse
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
TOPIC_DIRS = {"data", "models", "policies", "control", "skills", "tasks", "transfer", "embodiment", "evaluation", "architectures"}
ENTRY = re.compile(r"\[(\d{4})\] \[([^\]]+)\]\((https://[^\s]+)\)")
ARXIV = re.compile(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5})")


def display_title(title):
    # Match the plain text conventions for math in paper names.
    plain = title.replace(r"\nabla", "∇").translate(str.maketrans("", "", "$_{}"))
    return " ".join(plain.split())


def check_titles(papers):
    ids = sorted(papers)
    for start in range(0, len(ids), 100):
        if start:
            time.sleep(3.5)
        batch = ids[start:start + 100]
        url = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(batch)
        try:
            with urlopen(url, timeout=60) as response:
                feed = ET.parse(response)
        except (OSError, ET.ParseError) as exc:
            yield f"arXiv verification incomplete at {batch[0]} ({exc})"
            return
        found = {}
        for item in feed.findall("{*}entry"):
            key = item.findtext("{*}id", "").split("/")[-1].split("v")[0]
            found[key] = display_title(item.findtext("{*}title", ""))
        for key in batch:
            if key not in found:
                yield f"{key} missing from arXiv response"
            elif display_title(papers[key]) != found[key]:
                yield f"{key} expected {found[key]!r}, found {papers[key]!r}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arxiv", action="store_true", help="query current titles online")
    args = parser.parse_args()
    errors = []
    records = {}
    primary_urls = set()
    architecture_urls = set()
    papers = {}
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    topics = set()
    links = []
    entries = 0
    for path in sorted(ROOT.rglob("*.md")):
        name = path.relative_to(ROOT).as_posix()
        if name.startswith("."):
            continue
        body = path.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^\s)]+\.md)(?:#[^)]*)?\)", body):
            if "://" in link:
                continue
            target = (path.parent / link).resolve()
            if not target.is_file():
                errors.append(f"{name} broken link {link}")
            elif not name.startswith("docs/") and target.name not in {"README.md", "AGENTS.md"}:
                if not target.is_relative_to(ROOT / "docs"):
                    links.append((name, target))
        if name in {"README.md", "AGENTS.md"} or name.startswith("docs/"):
            continue
        topics.add(path)
        if path.parent.parent != ROOT or path.parent.name not in TOPIC_DIRS:
            errors.append(f"{name} outside the topic directories")
        heading = body.partition("\n")[0].removeprefix("## ")
        if index.splitlines().count(f"- [{heading}]({name})") != 1:
            errors.append(f"{name} expected one README bullet matching the title and path")
        if not body.startswith("## "):
            errors.append(f"{name} missing topic heading")
        elif not re.match(r"## [^\n]+\n\n> \S[^\n]*\n\n### \d{4}\n", body):
            errors.append(f"{name} expected a scope note between the title and first year")
        seen = set()
        year = None
        for number, line in enumerate(body.splitlines(), 1):
            pos = f"{name}:{number}"
            if not line or line.startswith("> ") or (number == 1 and line.startswith("## ")):
                continue
            if re.fullmatch(r"### \d{4}", line):
                if year and year <= line[4:]:
                    errors.append(f"{pos} years must descend")
                year = line[4:]
                continue
            match = ENTRY.fullmatch(line)
            if not match:
                errors.append(f"{pos} invalid entry or heading")
                continue
            entries += 1
            date, title, url = match.groups()
            if date != year:
                errors.append(f"{pos} year does not match section")
            if arxiv := ARXIV.fullmatch(url):
                key = arxiv[1]
                papers[key] = title
                if date != "20" + key[:2]:
                    errors.append(f"{pos} wrong arXiv submission year")
            elif "arxiv.org/" in url:
                errors.append(f"{pos} use canonical arXiv abstract URL")
            if url in seen:
                errors.append(f"{pos} duplicate URL")
            seen.add(url)
            if path.parent.name == "architectures":
                architecture_urls.add(url)
            else:
                primary_urls.add(url)
            if records.setdefault(url, line) != line:
                errors.append(f"{pos} inconsistent cross-listing for {url}")
        if not seen:
            errors.append(f"{name} contains no papers")
    for url in sorted(architecture_urls - primary_urls):
        errors.append(f"Architecture entry missing a primary topic: {url}")
    for source, target in links:
        if target not in topics:
            errors.append(f"{source} must link directly to an active topic instead of {target}")
    print(f"{len(topics)} topics, {entries} entries, {len(records)} unique URLs, {len(papers)} arXiv IDs")
    if args.arxiv:
        errors.extend(check_titles(papers))
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
