"""مولّد تلقائياً — مكتبة dvc_s3 لـ APL.

مكتبة dvc_s3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dvc_s3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DVC_S3_FUNCS = {
    "دفك_س_3_S_3_ملف_سيستيم": "dvc_s3.S3FileSystem",
    "دفك_س_3_S_3_ملف_سيستيم_اربط_فيرسيون": "dvc_s3.S3FileSystem.join_version",
    "دفك_س_3_S_3_ملف_سيستيم_فس": "dvc_s3.S3FileSystem.fs",
    "دفك_س_3_S_3_ملف_سيستيم_فيرسيون_مسار": "dvc_s3.S3FileSystem.version_path",
    "دفك_س_3_S_3_ملف_سيستيم_قسّم_فيرسيون": "dvc_s3.S3FileSystem.split_version",
    "دفك_س_3_S_3_ملف_سيستيم_كوليسك_فيرسيون": "dvc_s3.S3FileSystem.coalesce_version",
    "دفك_س_3_S_3_ملف_سيستيم_ونستريب_بروتوكول": "dvc_s3.S3FileSystem.unstrip_protocol",
    "دفك_س_3_هومان_ريدابل_إلى_بايتات": "dvc_s3.human_readable_to_bytes",
}

DVC_S3_CONSTS = {
    "دفك_س_3_S_3_ملف_سيستيم_PARAM_تشيكسوم": "dvc_s3.S3FileSystem.PARAM_CHECKSUM",
    "دفك_س_3_S_3_ملف_سيستيم_فيرسيون_ID_KEY": "dvc_s3.S3FileSystem.VERSION_ID_KEY",
}

IMPORT_MODULES = ['dvc_s3']
IMPORT_CHECK = r"(?<![\w.])(?:dvc_s3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DVC_S3_HELP = [
    "# dvc_s3 - مكتبة dvc_s3 للغة APL",
]

_DVC_S3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dvc_s3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DVC_S3_CONSTS:
        return DVC_S3_CONSTS[word]
    if word in DVC_S3_FUNCS:
        return DVC_S3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DVC_S3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DVC_S3_TOKEN.sub(_dvc_s3_replace, text)
