#!/usr/bin/env python3
"""Render index.html for the Taleem download page.

Reads release.json (written by the publish workflow) and writes index.html.
Without release.json the page renders its pre-release state: no version,
no size and no hashes, because those values must come from a real build.
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "index.html"
FACTS = ROOT / "release.json"
OWNER = "yaqeen-app"
REPO = "taleem-app"

STYLE = """
body{margin:0;font-family:system-ui,"Noto Naskh Arabic",sans-serif;background:#12211f;color:#eaf3f0;display:flex;min-height:100vh;align-items:center;justify-content:center}
.c{max-width:520px;margin:24px;padding:28px;background:#1b2f2b;border-radius:20px;text-align:center}
h1{margin:0 0 6px;font-size:34px;color:#8fdcb8}
h2{margin:26px 0 8px;font-size:19px;color:#8fdcb8;text-align:right}
p{line-height:1.9;margin:8px 0}
a.b{display:block;margin:20px 0 8px;padding:14px;border-radius:14px;background:#31a97c;color:#fff;font-weight:700;text-decoration:none;font-size:18px}
a.b.pending{background:#2b4a42;color:#b9d6cc;font-weight:400;font-size:16px}
ol.s{text-align:right;padding:0 22px 0 0;margin:10px 0;line-height:2}
ol.s li{margin:0 0 6px}
small,code{color:#a8c3ba;word-break:break-all;font-size:12px}
.en{direction:ltr;text-align:left;margin-top:22px;border-top:1px solid #2f4d46;padding-top:14px}
.en h2{text-align:left}
a{color:#8fdcb8}
"""

DESC_AR = "تطبيق تعليمي مجاني للأطفال من ٣ إلى ١٠ سنوات: الحروف والأرقام والقرآن والإنجليزي، بلا إعلانات."

STEPS_AR = """<ol class="s">
<li>اضغط زر التحميل من متصفح الهاتف (كروم أو غيره).</li>
<li>لو ظهر تحذير «هذا النوع من الملفات قد يضر جهازك»، اختر «تنزيل على أي حال».</li>
<li>افتح الملف من الإشعار، أو من مجلد «التنزيلات» في الهاتف.</li>
<li>أندرويد هيسألك السماح بالتثبيت من هذا المصدر: اسمح للمتصفح فقط.</li>
<li>اضغط «تثبيت»، وبعد ما يخلص ارجع للمتصفح واقفل السماح تاني.</li>
<li>افتح التطبيق. لو عندك نسخة قديمة موقّعة بمفتاح توقيع مختلف، احذفها الأول.</li>
</ol>"""

STEPS_EN = """<ol class="s">
<li>Tap the download button in your phone's browser.</li>
<li>If Chrome warns that this type of file can harm your device, choose "Download anyway".</li>
<li>Open the file from the notification, or from the Downloads folder.</li>
<li>Android will ask to allow installs from this source. Allow it for the browser only.</li>
<li>Tap "Install", then go back and turn that permission off again.</li>
<li>Open the app. If an older copy was signed with a different key, uninstall it first.</li>
</ol>"""


def render(facts):
    if facts:
        version = facts["version"]
        asset = facts["asset"]
        size_mb = facts["size_bytes"] / (1024 * 1024)
        size_txt = f"{size_mb:.1f}"
        url = f"https://github.com/{OWNER}/{REPO}/releases/latest/download/{asset}"
        new = "".join(f"<li>{line}</li>" for line in facts.get("changelog", []))
        new_block = f'<ul class="s">{new}</ul>' if new else ""
        ar = f"""<h1>تعلّم</h1>
<p>{DESC_AR}</p>
<a class="b" href="{url}">تحميل الإصدار {version} (APK، {size_txt} ميجابايت)</a>
<h2>خطوات التثبيت</h2>
{STEPS_AR}
<p><small>الإصدار: {version} (build {facts.get("version_code", "")}) · الحجم: {size_txt} ميجابايت · تاريخ النشر: {facts.get("published_at", "")}</small></p>
<p><small>بصمة الملف SHA-256:<br><code>{facts["sha256"]}</code></small></p>
<p><small>بصمة شهادة التوقيع SHA-256:<br><code>{facts["cert_sha256"]}</code></small></p>
<h2>الجديد في هذا الإصدار</h2>
{new_block}
<div class="en">
<h2>Taleem</h2>
<p>A free educational app for children aged 3 to 10: Arabic letters, numbers, Quran and English. No ads.</p>
<p><small>Version {version}, {size_txt} MB. Android will ask you to allow installs from this source.</small></p>
<p><small>File SHA-256:<br><code>{facts["sha256"]}</code></small></p>
<p><small>Signing certificate SHA-256:<br><code>{facts["cert_sha256"]}</code></small></p>
{STEPS_EN}
<p><small><a href="https://github.com/{OWNER}/{REPO}/releases">All versions</a></small></p>
</div>"""
    else:
        ar = f"""<h1>تعلّم</h1>
<p>{DESC_AR}</p>
<a class="b pending" href="https://github.com/{OWNER}/{REPO}">الإصدار الأول لسه بيتجهّز — الرابط هيشتغل أول ما ينزل</a>
<h2>خطوات التثبيت</h2>
{STEPS_AR}
<p><small>لما الإصدار الأول ينزل، الصفحة دي هتعرض رقم الإصدار والحجم وبصمة الملف وبصمة شهادة التوقيع.</small></p>
<div class="en">
<h2>Taleem</h2>
<p>A free educational app for children aged 3 to 10: Arabic letters, numbers, Quran and English. No ads.</p>
<p><small>The first version is being prepared. The download link, version, size and hashes appear here as soon as it ships.</small></p>
{STEPS_EN}
</div>"""
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>تعلّم - تحميل التطبيق</title>
<style>{STYLE}</style>
</head>
<body>
<div class="c">
{ar}
</div>
</body>
</html>
"""


def main():
    facts = json.loads(FACTS.read_text(encoding="utf-8")) if FACTS.exists() else None
    OUT.write_text(render(facts), encoding="utf-8")
    print(f"wrote {OUT} ({'release ' + facts['version'] if facts else 'pre-release state'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
