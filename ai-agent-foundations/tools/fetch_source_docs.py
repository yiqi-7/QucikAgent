# 将原文正文抓取并合并进 docs
#
# 说明：本脚本仅供个人学习使用。抓取内容版权归原作者所有，公开分发存在风险。
#
# 用法：
#   python tools/fetch_source_docs.py
#
import html
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
UA = {"User-Agent": "Mozilla/5.0 (compatible; learning-notes/1.0)"}

# 章节文件 -> 原文路径
PAGES = {
    "01-intro.md": "/ai-agent/ai-agent-intro.html",
    "02-components.md": "/ai-agent/ai-agent-core.html",
    "03-terminology.md": "/ai-agent/ai-terminology.html",
    "04-working-principle.md": "/ai-agent/ai-agent-working-principle.html",
    "05-architecture.md": "/ai-agent/ai-architecture.html",
    "06-llm.md": "/ai-agent/ai-agent-llm.html",
    "07-multimodal.md": "/ai-agent/llm-multimodal.html",
    "08-prompt-engineering.md": "/ai-agent/prompt-engineering.html",
    "09-token.md": "/ai-agent/token-intro.html",
    "10-reasoning-planning.md": "/ai-agent/reasoning-planning.html",
    "11-vector-database.md": "/ai-agent/vector-database.html",
    "12-rag.md": "/ai-agent/retrieval-augmented-generation.html",
    "13-context-engineering.md": "/ai-agent/agent-context-engineering.html",
    "14-agent-architecture.md": "/ai-agent/agent-architecture.html",
    "15-agent.md": "/ai-agent/python-ai-agent.html",
    "16-tools.md": "/ai-agent/ai-agent-function-calling.html",
    "17-memory.md": "/ai-agent/ai-agent-memory-system-design.html",
    "18-environment.md": "/ai-agent/ai-agent-python-setup.html",
    "19-qa.md": "/ai-agent/ai-agent-answer-demo.html",
    "20-planning.md": "/ai-agent/python-reasoning-planning.html",
    "21-rag.md": "/ai-agent/python-rag.html",
    "22-multi-agent.md": "/ai-agent/multi-agent-system.html",
    "23-integrations.md": "/ai-agent/tools-integration.html",
    "24-multimodal.md": "/ai-agent/multimodal-agent.html",
    "25-evaluation-safety.md": "/ai-agent/evaluation-safety-alignment.html",
    "26-production.md": "/ai-agent/production-deployment.html",
    "27-vertical-apps.md": "/ai-agent/vertical-applications.html",
    "28-transformers.md": "/ai-agent/hugging-face-transformers.html",
}

BASE = "https://www.runoob.com"
CUT_MARKERS = ['<div class="page-share', '<div class="previous-next']


def fetch(path: str) -> str:
    url = BASE + path
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8", "ignore")
    body = raw.split('<div class="article-body">', 1)[-1]
    for marker in CUT_MARKERS:
        i = body.find(marker)
        if i > 0:
            body = body[:i]
            break
    return body


def inline(t: str) -> str:
    t = re.sub(r"<strong>.*?</strong>", lambda m: "**" + re.sub(r"<[^>]+>", "", m.group(0)) + "**", t, flags=re.S)
    t = re.sub(r"<code>(.*?)</code>", lambda m: "`" + re.sub(r"<[^>]+>", "", m.group(1)) + "`", t, flags=re.S)
    t = re.sub(r"<a[^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>", lambda m: f"[{re.sub(r'<[^>]+>', '', m.group(2))}]({m.group(1)})", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).strip()


def to_markdown(body: str) -> str:
    parts = []
    # 表格（必须在其它替换前处理，避免被宽泛的正则吞掉）
    def table(m):
        html_tbl = m.group(0)
        rows = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", html_tbl, re.S):
            cells = [inline(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |", "|" + "|".join(["---"] * width) + "|"]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n" + "\n".join(out) + "\n\n"

    body = re.sub(r"<table[^>]*>.*?</table>", table, body, flags=re.S)
    # 代码块
    body = re.sub(
        r"<pre[^>]*>(.*?)</pre>",
        lambda m: "\n```\n" + html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip("\n") + "\n```\n",
        body,
        flags=re.S,
    )
    # 图片
    body = re.sub(r"<img[^>]*src=\"([^\"]+)\"[^>]*>", lambda m: f"\n![配图]({m.group(1)})\n", body)
    # 标题
    for level in range(1, 7):
        body = re.sub(rf"<h{level}[^>]*>(.*?)</h{level}>", lambda m: "\n" + "#" * level + " " + inline(m.group(1)) + "\n", body, flags=re.S)
    # 列表
    body = re.sub(r"<li[^>]*>(.*?)</li>", lambda m: "\n- " + inline(m.group(1)), body, flags=re.S)
    body = re.sub(r"</?(ul|ol|li)[^>]*>", "\n", body)
    # 段落
    body = re.sub(r"<p[^>]*>(.*?)</p>", lambda m: "\n" + inline(m.group(1)) + "\n", body, flags=re.S)
    body = re.sub(r"<br\s*/?>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    body = re.sub(r"[ \t]+\n", "\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    body = re.sub(r"\n\s*\n", "\n\n", body)
    return body.strip()


def main() -> int:
    failures = []
    for name, path in PAGES.items():
        try:
            body = fetch(path)
            md = to_markdown(body)
            target = DOCS / name
            note = (
                f"\n\n---\n\n"
                f"> 本文为在线教程同章节正文的完整抓取。\n"
                f"> 原文：{BASE}{path}\n"
                f"> 版权归原作者所有，仅作个人学习参考。\n"
            )
            target.write_text(md + note, encoding="utf-8")
            print(f"ok   {name:32s} {len(md):7d} chars")
        except Exception as exc:  # noqa: BLE001
            failures.append((name, exc))
            print(f"FAIL {name}: {exc}")
        time.sleep(0.5)
    print(f"\ndone: {len(PAGES) - len(failures)} ok, {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
