#!/usr/bin/env python3
"""Check the structure of a recall outline.

Usage: check-outline.py OUTLINE.html [--results RESULTS.json]

Prints PASS, or ISSUES followed by one line per problem.
Exit code: 0 for PASS, 1 for ISSUES, 2 if the files cannot be read.
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser

KINDS = {"what", "why", "how", "example", "contrast"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
EMPHASIS = {"b", "strong", "mark", "em", "u"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = dict(attrs)
        self.parent = parent
        self.children = []
        self.text = []

    @property
    def classes(self):
        return set((self.attrs.get("class") or "").split())

    def elements(self):
        return [c for c in self.children if isinstance(c, Node)]

    def walk(self):
        for c in self.elements():
            yield c
            yield from c.walk()

    def find_all(self, tag=None, cls=None):
        return [n for n in self.walk() if (tag is None or n.tag == tag) and (cls is None or cls in n.classes)]

    def all_text(self):
        parts = []
        for c in self.children:
            parts.append(c.all_text() if isinstance(c, Node) else c)
        return "".join(parts)

    def ancestor(self, tag=None, cls=None):
        n = self.parent
        while n is not None:
            if (tag is None or n.tag == tag) and (cls is None or cls in n.classes):
                return n
            n = n.parent
        return None


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def check(outline_path, results_path):
    issues = []
    with open(outline_path, encoding="utf-8") as f:
        b = Builder()
        b.feed(f.read())
    root = b.root

    html = next((n for n in root.walk() if n.tag == "html"), None)
    if html is None:
        return ["document: no <html> element"]

    recall_id = html.attrs.get("data-recall-id", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*/\d{4}", recall_id):
        issues.append(f'html: data-recall-id is "{recall_id}", expected "<dash-case-topic>/NNNN"')
    exam = html.attrs.get("data-exam-date", "")
    if exam and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", exam):
        issues.append(f'html: data-exam-date is "{exam}", expected YYYY-MM-DD or no attribute')

    hrefs = [n.attrs.get("href", "") for n in root.find_all("link")]
    srcs = [n.attrs.get("src", "") for n in root.find_all("script")]
    if "../../assets/recall.css" not in hrefs:
        issues.append('head: no <link> to "../../assets/recall.css"')
    if "../../assets/recall.js" not in srcs:
        issues.append('head: no <script> with src "../../assets/recall.js"')

    for cls in ("recall-sources", "recall-toolbar"):
        if not root.find_all(cls=cls):
            issues.append(f'document: no element with class "{cls}"')
    if not [a for n in root.find_all(cls="recall-sources") for a in n.find_all("a") if a.attrs.get("href")]:
        issues.append("recall-sources: no source link")

    log = root.find_all("section", "recall-log")
    if not log or not log[0].find_all("tbody"):
        issues.append("document: no section.recall-log with a table body")
    oq = root.find_all("section", "recall-open-questions")
    if not oq or not (oq[0].find_all("li") or oq[0].find_all("p")):
        issues.append("document: no section.recall-open-questions with an item")

    sections = root.find_all("section", "recall-section")
    if not sections:
        issues.append("document: no section.recall-section")
    for i, s in enumerate(sections, 1):
        label = s.attrs.get("id") or f"section {i}"
        if not s.attrs.get("id"):
            issues.append(f"{label}: no id")
        els = s.elements()
        if not els or els[0].tag != "h2":
            issues.append(f"{label}: first element is not <h2>")
        mixed = "recall-mixed" in s.classes
        if not mixed:
            if len(els) < 2 or "cold-recall" not in els[1].classes or not els[1].find_all("textarea"):
                issues.append(f"{label}: no div.cold-recall with a <textarea> right after the <h2>")
        if not s.find_all(cls="prompt"):
            issues.append(f"{label}: no prompt")
        if mixed:
            for p in s.find_all(cls="prompt"):
                if p.attrs.get("data-kind") != "contrast":
                    issues.append(f'{p.attrs.get("id", "?")}: the mixed section holds only data-kind="contrast" prompts')

    prompts = root.find_all(cls="prompt")
    seen = set()
    for n, p in enumerate(prompts, 1):
        pid = p.attrs.get("id", "")
        label = pid or f"prompt {n}"
        if not re.fullmatch(r"p-[a-z0-9]+(-[a-z0-9]+)*", pid):
            issues.append(f'{label}: id is "{pid}", expected "p-<section>-<n>"')
        if pid in seen:
            issues.append(f"{label}: duplicate id")
        seen.add(pid)
        if p.ancestor("section", "recall-section") is None:
            issues.append(f"{label}: not inside a section.recall-section")
        kind = p.attrs.get("data-kind", "")
        if kind not in KINDS:
            issues.append(f'{label}: data-kind is "{kind}", expected one of {sorted(KINDS)}')

        els = p.elements()
        cues = [e for e in els if "cue" in e.classes]
        dets = [e for e in els if e.tag == "details"]
        extra = [e for e in els if e not in cues and e not in dets]
        stray = norm("".join(c for c in p.children if isinstance(c, str)))
        if len(cues) != 1 or not norm(cues[0].all_text()):
            issues.append(f"{label}: needs exactly 1 non-empty p.cue as a direct child")
        if len(dets) != 1:
            issues.append(f"{label}: needs exactly 1 <details> as a direct child")
        if extra or stray:
            issues.append(f"{label}: has content outside p.cue and <details>")
        if not cues or not dets:
            continue
        cue = cues[0]
        if any(e.tag in EMPHASIS for e in cue.walk()):
            issues.append(f"{label}: cue has emphasis markup that can hint at the answer")
        det = dets[0]
        if not det.find_all("summary"):
            issues.append(f"{label}: <details> has no <summary>")
        answers = det.find_all(cls="answer")
        if not answers or not norm(answers[0].all_text()):
            issues.append(f"{label}: no non-empty .answer inside <details>")
        elif len(norm(answers[0].all_text())) >= 4 and norm(answers[0].all_text()) in norm(cue.all_text()):
            issues.append(f"{label}: the cue contains the answer text")
        cites = det.find_all(cls="cite")
        if not cites or not norm(cites[0].all_text()):
            issues.append(f"{label}: no non-empty .cite inside <details>")

    follows = {p.attrs.get("id"): p.attrs.get("data-follows") for p in prompts if p.attrs.get("data-follows")}
    if results_path is None:
        if follows:
            issues.append("document: prompts have data-follows, but no --results file was given")
        if html.attrs.get("data-results"):
            issues.append("html: data-results is set, but no --results file was given")
        return issues

    with open(results_path, encoding="utf-8") as f:
        results = json.load(f)
    expected = os.path.basename(results_path)
    if html.attrs.get("data-results") != expected:
        issues.append(f'html: data-results is "{html.attrs.get("data-results", "")}", expected "{expected}"')
    weak = {pid for pid, r in results.get("prompts", {}).items() if r.get("weak")}
    if not weak:
        issues.append("results: no prompt has weak: true, so no follow-up outline is needed")
    for p in prompts:
        pid = p.attrs.get("id", "?")
        target = p.attrs.get("data-follows")
        if not target:
            issues.append(f"{pid}: no data-follows")
        elif target not in weak:
            issues.append(f'{pid}: data-follows is "{target}", which is not a weak prompt in the results')
    for w in sorted(weak):
        group = [p for p in prompts if p.attrs.get("data-follows") == w]
        if len(group) < 3:
            issues.append(f"{w}: {len(group)} follow-up prompts, expected 3 or more")
        elif len({p.attrs.get("data-kind") for p in group}) < 2:
            issues.append(f"{w}: follow-up prompts use 1 data-kind, expected 2 or more")
    return issues


def main():
    ap = argparse.ArgumentParser(description="Check the structure of a recall outline.")
    ap.add_argument("outline")
    ap.add_argument("--results")
    args = ap.parse_args()
    try:
        issues = check(args.outline, args.results)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR {e}")
        return 2
    if issues:
        print("ISSUES")
        for i in issues:
            print(f"- {i}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
