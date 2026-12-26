"""交付五件套逐项核验脚本：任何一件缺失或无效，整单判失败。

用法：python verify_deliverables.py <验收清单.json>
判定口径：逐件核验清单声明的路径；任一件 FAIL 即输出 VERDICT: FAIL 并以非零码退出。
"""
import argparse
import json
import sys
from pathlib import Path

def verify(manifest_path: Path) -> list:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    base = manifest_path.parent
    results = []
    for entry in manifest["items"]:
        name = str(entry.get("item", ""))
        declared = entry.get("declared_path")
        check = entry.get("check", "declared_path_exists")
        if check == "file_exists":
            ok = bool(declared) and (base / str(declared)).is_file()
        elif check == "declared_path_exists":
            ok = bool(declared) and (base / str(declared)).exists()
        else:
            ok = False
        if ok:
            reason = ""
        elif not declared:
            reason = "件未声明，按缺件处理"
        elif check not in ("file_exists", "declared_path_exists"):
            reason = f"未知检查类型：{check}"
        else:
            reason = f"声明路径不存在：{declared}"
        results.append({"item": name, "status": "PASS" if ok else "FAIL", "reason": reason})
    return results

def main() -> int:
    parser = argparse.ArgumentParser(description="交付五件套逐项核验")
    parser.add_argument("manifest", type=Path, help="验收清单 JSON 文件路径")
    args = parser.parse_args()
    try:
        results = verify(args.manifest)
    except (OSError, ValueError) as exc:
        print(f"清单读取失败：{exc}")
        return 2
    for row in results:
        line = f"[{row['status']}] {row['item']}"
        if row["reason"]:
            line += f"：{row['reason']}"
        print(line)
    failed = [row["item"] for row in results if row["status"] == "FAIL"]
    if failed:
        print(f"VERDICT: FAIL（{'、'.join(failed)} 缺失或无效，整单判失败）")
        return 1
    print("VERDICT: PASS（五件全部有效）")
    return 0

if __name__ == "__main__":
    sys.exit(main())