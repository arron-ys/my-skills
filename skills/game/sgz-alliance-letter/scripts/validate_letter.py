#!/usr/bin/env python3
"""Conservative offline validator. Not an in-game parser."""
import argparse
import json
import re
import sys
from pathlib import Path

COLORS = "#&$@"
# 2026-12-17 live client display failure for the pair. Block either
# character conservatively; their individual behavior is not established.
INCOMPATIBLE_CHARS = "〔〕"
LEX = Path(__file__).resolve().parents[1] / "references" / "sensitive-words.yaml"

def units(s):
    return max(len(s), len(s.encode("utf-16-le")) // 2)

def decode(body):
    errors, spans = [], []
    for number, line in enumerate(body.split(r"\n"), 1):
        active, buf = "", ""
        for c in line:
            if c in COLORS:
                if not active:
                    if buf:
                        spans.append((active, buf))
                    active, buf = c, ""
                elif c == active:
                    if not buf:
                        errors.append(f"line {number}: empty color span")
                    spans.append((active, buf))
                    active, buf = "", ""
                else:
                    errors.append(f"line {number}: nested/conflicting color {c}")
            else:
                buf += c
        if active:
            errors.append(f"line {number}: unclosed color {active}")
        if buf:
            spans.append((active, buf))
        spans.append(("", "\n"))
    if spans:
        spans.pop()
    return "".join(t for _, t in spans), spans, errors

def validate(title, body, channel, lex=None):
    lex = lex if lex is not None else json.loads(LEX.read_text(encoding="utf-8"))
    visible, spans, errors = decode(body)
    warnings = []
    # Separate game display compatibility from sensitive-word warnings.
    for field, value in (("title", title), ("body", body)):
        for c in INCOMPATIBLE_CHARS:
            if c in value:
                errors.append(
                    f"{field}: incompatible game character {c!r} U+{ord(c):04X}; "
                    "use ordinary labels and spaces, do not silently alter names"
                )
    if not title.strip() or units(title) > 15:
        errors.append("title must have 1–15 characters")
    if any(c in title for c in COLORS + "\\\r\n"):
        errors.append("title must be plain text")
    if not visible.strip():
        errors.append("empty body")
    if "\n" in body or "\r" in body or "/n" in body or re.search(r"\\(?!n)", body):
        errors.append(r"use literal \n only; no actual newline or unknown escape")
    if channel == "decree" and units(body) > 1000:
        errors.append("decree body exceeds 1000")
    elif channel == "decree" and units(body) > 950:
        warnings.append("decree above recommended 950 budget")
    elif channel == "mail" and units(body) > 950:
        warnings.append("mail body limit unknown; verify in client")
    for entry in lex["entries"]:
        term = entry["term"]
        # Match decoded visible content, not the syntax.
        pattern = (r"(?<![A-Za-z0-9_])" + re.escape(term) + r"(?![A-Za-z0-9_])"
                   if entry["match"] == "ascii_word" else re.escape(term))
        if re.search(pattern, title + "\n" + visible, re.I if entry["match"] == "ascii_word" else 0):
            warnings.append(f"{term}: {entry['status']}; {entry['action']}")
    return dict(ok=not errors, errors=errors, warnings=warnings,
                title_chars=len(title), body_chars=len(body), conservative_units=units(body),
                visible_text=visible, spans=spans)

def self_test():
    # Synthetic scenarios, not live game/AI acceptance tests.
    a = r"#【行动时间】#&今天18:00&\n#【行动目标】#攻占示例城(100,200)\n#【参与人员】#全盟"
    cases = [
        ("TC01", "攻城", a, "decree", True, None),
        ("TC02", "双轮", a.replace("18:00", "13:00、17:00"), "decree", True, None),
        ("TC03", "双线", a+r"\n$河东：$攻城\n$司隶：$翻地", "decree", True, None),
        ("TC04", "攻略", r"#【案例】#\n$模拟数据$仅供演示", "mail", True, None),
        ("TC05", "图解", r"&┏━━┓&\n&┃敌┃&\n&┗━━┛&\n▼\n$【主力】$", "decree", True, None),
        ("TC06", "名单", "、".join(f"模拟{i:03}" for i in range(1,174)), "mail", True, None),
        ("TC07", "超长", "甲"*1001, "decree", False, None),
        ("TC08", "异常", r"#【行动时间】#&未确认\n主力", "decree", False, None),
        ("TC09", "提醒", "今日集火", "decree", True, "confirmed_user"),
        ("TC10", "名单", "玩家日甲", "decree", True, "confirmed_user"),
        ("TC11", "提醒", "q", "mail", True, "historical_unverified"),
        ("TC12", "边界", "甲"*998+"今天18:00", "decree", False, None),
    ]
    for ident, title, body, channel, ok, warning in cases:
        result = validate(title, body, channel)
        assert result["ok"] == ok, (ident, result)
        if warning:
            assert any(warning in w for w in result["warnings"]), (ident, result)
        if ident == "TC06":
            assert len(result["visible_text"].split("、")) == 173
        if ident == "TC10":
            assert result["visible_text"] == body
        print(ident, "PASS (static)")
    assert validate("边界", "甲"*1000, "decree")["ok"]
    assert not validate("边界", "甲"*999+"😀", "decree")["ok"]
    assert not validate("甲"*16, "正文", "mail")["ok"]
    assert not validate("标题", "#甲&乙&甲#", "mail")["ok"]
    assert not validate("标题", "甲\n乙", "mail")["ok"]
    assert decode(r"#标题#\n&时间&")[0] == "标题\n时间"
    print("6 boundary checks PASS")
    for channel in ("mail", "decree"):
        for title, body in (("战功送上门了", "准备迎敌"), ("迎敌", "战功送上门了"), ("迎敌", "战功送&上&门了")):
            result = validate(title, body, channel)
            assert result["ok"] and any(w.startswith("上门: confirmed_user;") for w in result["warnings"]), result
        result = validate("迎敌", "战功就在眼前", channel)
        assert result["ok"] and not result["warnings"], result
        result = validate("名单", "模拟上门甲", channel)
        assert result["visible_text"] == "模拟上门甲" and any(w.startswith("上门: confirmed_user;") for w in result["warnings"]), result
    print("10 sensitive-word regression checks PASS")

    # 2026-12-17: anonymized compatibility regression, not a live client test.
    old_diagram = r"　 $〔邻〕〔邻〕$\n$〔邻〕$#〔鼓〕#$〔邻〕$\n　 $〔邻〕〔邻〕$"
    fixed_diagram = r"　$邻　邻$\n$邻$　#鼓#　$邻$\n　$邻　邻$"
    expected = "　邻　邻\n邻　鼓　邻\n　邻　邻"
    count = 0
    for channel in ("mail", "decree"):
        result = validate("示例图解", old_diagram, channel)
        assert not result["ok"] and all(
            any(f"U+{ord(c):04X}" in e for e in result["errors"])
            for c in INCOMPATIBLE_CHARS
        ), result
        assert not result["warnings"], result  # not a sensitive-word event
        count += 1
        for c in INCOMPATIBLE_CHARS:
            for title, body, field in (
                ("示例" + c, "正文", "title"),
                ("示例", "$邻" + c + "$", "body"),
            ):
                result = validate(title, body, channel)
                assert not result["ok"] and any(
                    e.startswith(field + ": incompatible game character")
                    and f"U+{ord(c):04X}" in e for e in result["errors"]
                ), result
                count += 1
        result = validate("示例图解", fixed_diagram, channel)
        assert result["ok"] and not result["warnings"], result
        assert result["visible_text"] == expected, result
        assert [span for span in result["spans"] if span[0]] == [
            ("$", "邻　邻"), ("$", "邻"), ("#", "鼓"),
            ("$", "邻"), ("$", "邻　邻")
        ], result
        count += 1
        result = validate("示例图解", r"#【集结提醒】#\n示例城(100,200)", channel)
        assert result["ok"] and not result["warnings"], result
        count += 1
    print(f"{count} character-compatibility regression checks PASS (static only)")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--channel", choices=("mail", "decree"), default="decree")
    p.add_argument("--title")
    p.add_argument("--body-file", type=Path)
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    if a.self_test:
        self_test()
        return 0
    if a.title is None or a.body_file is None:
        p.error("--title and --body-file required")
    result = validate(a.title, a.body_file.read_text(encoding="utf-8"), a.channel)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
