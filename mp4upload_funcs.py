"""مولّد تلقائياً — مكتبة mp4upload لـ APL.

مكتبة mp4upload للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mp4upload، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MP4UPLOAD_FUNCS = {
    "مب_4_وبلود_دونلودير_انسخ_ورل": "mp4upload.downloader.copy_url",
    "مب_4_وبلود_دونلودير_دونلود": "mp4upload.downloader.download",
    "مب_4_وبلود_مب_4_وبلود_باوس": "mp4upload.mp4upload.pause",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود": "mp4upload.mp4upload.Mp4upload",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_بارسير_هيديرس": "mp4upload.mp4upload.Mp4upload.parser_headers",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_جلب_فيرسيون": "mp4upload.mp4upload.Mp4upload.get_version",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_جيتنام": "mp4upload.mp4upload.Mp4upload.getname",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_جينيرات": "mp4upload.mp4upload.Mp4upload.generate",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_ضبط_هيدير": "mp4upload.mp4upload.Mp4upload.set_header",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_فورمات_كوكي": "mp4upload.mp4upload.Mp4upload.format_cookie",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_لوجير": "mp4upload.mp4upload.Mp4upload.logger",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_وساج": "mp4upload.mp4upload.Mp4upload.usage",
    "مب_4_وبلود_مب_4_وبلود_وساج": "mp4upload.mp4upload.usage",
}

MP4UPLOAD_CONSTS = {
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_URL": "mp4upload.mp4upload.Mp4upload.URL",
    "مب_4_وبلود_مب_4_وبلود_مب_4_وبلود_بريفيكس": "mp4upload.mp4upload.Mp4upload.PREFIX",
}

IMPORT_MODULES = ['mp4upload', 'mp4upload.downloader', 'mp4upload.mp4upload']
IMPORT_CHECK = r"(?<![\w.])(?:mp4upload)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MP4UPLOAD_HELP = [
    "# mp4upload - مكتبة mp4upload للغة APL",
]

_MP4UPLOAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mp4upload_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MP4UPLOAD_CONSTS:
        return MP4UPLOAD_CONSTS[word]
    if word in MP4UPLOAD_FUNCS:
        return MP4UPLOAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MP4UPLOAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MP4UPLOAD_TOKEN.sub(_mp4upload_replace, text)
