#!/usr/bin/env python3
"""Build reproducible recorded output-eval cases from real bundled HTML output."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "evals" / "fixtures"

COMMON_ASSERTIONS = [
    {"id": "semantic_report", "description": "Deliver a real semantic HTML report with a conclusion-first answer and limitations.", "required": ["<main class=\"report\">", "class=\"answer\"", "id=\"limitations\""], "forbidden": ["<title>{{title}}</title>", "{{body}}"], "weight": 2},
    {"id": "offline_safe", "description": "Keep scripts and essential resources self-contained without active network APIs or placeholder content.", "required": ["<style>"], "forbidden": ["<script src=", "fetch(", "XMLHttpRequest", "WebSocket"], "weight": 2},
]

CASES = {
    "document": {
        "prompt": "把这份包含文字、表格和视觉海报的文档整理成离线 HTML 报告。",
        "baseline": "# 社区活动运营手册\n\n报名、现场执行和复盘已经整理。岗位包括签到、引导和记录。海报见附件。",
        "assertions": [
            {"id": "document_fidelity", "description": "Preserve the actual table, visual image, alt text, source, and privacy boundary.", "required": ["<table>", "社区活动宣传海报", "data:image/svg+xml;base64", "公开版本不包含参与者手机号", "id=\"sources\""], "weight": 2}
        ],
    },
    "research": {
        "prompt": "把八周试点研究做成结论先行的可视化研究报告。",
        "baseline": "# 异步协作研究\n\n文档使用量上升，会议减少。建议明确负责人。",
        "assertions": [
            {"id": "research_evidence", "description": "Include real SVG charts, chart data, explicit sample limits, and a separate recommendation.", "required": ["class=\"line-chart\"", "class=\"bar-chart hbars\"", "查看图表数据", "样本仅覆盖四个团队", "建议"], "weight": 2}
        ],
    },
    "meeting": {
        "prompt": "把方案评审会议做成 recap，分开决定、提案、行动项和未决问题。",
        "baseline": "# 方案评审会\n\n决定先交付渲染器。后续完成测试和隐私复核。",
        "assertions": [
            {"id": "meeting_semantics", "description": "Keep confirmed decisions, proposals, open questions, and missing due dates semantically distinct.", "required": ["已确认决定", "讨论中的提案", "未决问题", "未明确", "accepted", "proposed"], "weight": 2}
        ],
    },
    "discussion": {
        "prompt": "把图片资源策略讨论整理成方案对比和共识报告。",
        "baseline": "# 图片资源策略\n\n可以内联或使用图床。没有 Key 时先内联。",
        "assertions": [
            {"id": "discussion_tradeoffs", "description": "Preserve all four resource options, trade-offs, consensus, and open validation questions.", "required": ["资源方案取舍", "全部内联", "公共图床", "私有图床", "HTML + assets", "后续验证"], "weight": 2}
        ],
    },
}


def assertion(item: dict) -> dict:
    result = {"failure_type": "missing_report_contract", **item}
    result.setdefault("forbidden", [])
    return result


def main() -> int:
    records = []
    with tempfile.TemporaryDirectory() as temp:
        for mode, case in CASES.items():
            output = Path(temp) / f"{mode}.html"
            result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_report.py"), str(FIXTURES / f"{mode}.json"), "-o", str(output), "--asset-mode", "offline"], capture_output=True, text=True)
            if result.returncode:
                print(result.stderr, file=sys.stderr)
                return result.returncode
            records.append({
                "id": f"{mode}_visual_report",
                "prompt": case["prompt"],
                "input_files": [f"fixtures/{mode}.json"],
                "baseline_output": case["baseline"],
                "with_skill_output": output.read_text(encoding="utf-8"),
                "assertions": [assertion(item) for item in [*COMMON_ASSERTIONS, *case["assertions"]]],
                "metadata": {"case_type": "recorded_fixture", "mode": mode, "renderer": "bundled-python-stdlib"},
                "human_review": {"status": "pending", "expected_winner": "with_skill", "human_notes": "Visual preference, content usefulness, and audience fit have not been blind reviewed."},
            })
    target = ROOT / "evals" / "output_cases.jsonl"
    target.write_text("".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records), encoding="utf-8")
    print(f"wrote {len(records)} recorded cases to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
