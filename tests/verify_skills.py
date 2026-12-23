#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 skills/ 结构与 collection-db 脚本可用性。"""
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def main():
    ok = True
    names = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
    print(f"技能数：{len(names)}")
    for n in names:
        d = os.path.join(SKILLS, n)
        sk = os.path.join(d, "SKILL.md")
        problems = []
        if not os.path.exists(sk):
            problems.append("缺 SKILL.md")
        else:
            t = read(sk)
            if not t.startswith("---"):
                problems.append("frontmatter 缺失")
            m = re.search(r"^name:\s*(.+)$", t, re.M)
            if not m or m.group(1).strip() != n:
                problems.append("frontmatter name 与目录不一致")
            if not re.search(r"^description:\s*.+", t, re.M):
                problems.append("缺 description")
            body = t.split("---", 2)[-1]
            if len(body.strip()) < 300:
                problems.append("正文过短")
        ex = [f for f in os.listdir(d) if f != "SKILL.md"]
        if not ex:
            problems.append("无 references/examples/scripts")
        if problems:
            ok = False
            print(f"  [FAIL] {n}: {'; '.join(problems)}")
        else:
            print(f"  [OK]   {n}  ({len(ex)} 个附加项)")

    # collection-db 实跑
    vdir = os.path.join(SKILLS, "collection-db")
    vpy = os.path.join(vdir, "scripts", "vault.py")
    demo = os.path.join(vdir, "examples", "demo-items.jsonl")
    if os.path.exists(vpy) and os.path.exists(demo):
        tmp = tempfile.mkdtemp()
        db = os.path.join(tmp, "t.db")
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        def run(args):
            return subprocess.run([sys.executable, vpy, "--db", db] + args, capture_output=True, text=True, encoding="utf-8", env=env)
        run(["init"])
        r = run(["import", demo])
        print("  vault import:", (r.stdout or r.stderr).strip().splitlines()[-1] if (r.stdout or r.stderr) else "?")
        r = run(["stats"])
        st = r.stdout or ""
        print("  vault stats:", st.strip().splitlines()[0] if st.strip() else "?")
        r = run(["digest"])
        body = r.stdout or ""
        if "吃灰清单" not in body or "本周挑 3 条" not in body:
            print("  [FAIL] digest 输出缺少关键段落")
            ok = False
        else:
            print("  [OK]   vault digest 输出正常")
    else:
        print("  [FAIL] collection-db 脚本或示例缺失")
        ok = False

    print("结果:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()
