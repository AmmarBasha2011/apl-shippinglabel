"""مولّد تلقائياً — مكتبة shippinglabel لـ APL.

مكتبة shippinglabel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shippinglabel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHIPPINGLABEL_FUNCS = {
    "شيبينجلابيل_اقرأ_بيفينف": "shippinglabel.read_pyvenv",
    "شيبينجلابيل_بروجيكت_لينكس": "shippinglabel.ProjectLinks",
    "شيبينجلابيل_تشيكسوم_تشيك_شا_256_هاش": "shippinglabel.checksum.check_sha256_hash",
    "شيبينجلابيل_تشيكسوم_جلب_ريكورد_ينتري": "shippinglabel.checksum.get_record_entry",
    "شيبينجلابيل_تشيكسوم_جلب_شا_256_هاش": "shippinglabel.checksum.get_sha256_hash",
    "شيبينجلابيل_تشيكسوم_جلب_مد_5_هاش": "shippinglabel.checksum.get_md5_hash",
    "شيبينجلابيل_ريكويريمينتس_اقرأ_ريكويريمينتس": "shippinglabel.requirements.read_requirements",
    "شيبينجلابيل_ريكويريمينتس_بارس_بيبروجيكت_ديبيندينسيس": "shippinglabel.requirements.parse_pyproject_dependencies",
    "شيبينجلابيل_ريكويريمينتس_بارس_بيبروجيكت_يكستراس": "shippinglabel.requirements.parse_pyproject_extras",
    "شيبينجلابيل_ريكويريمينتس_بارس_ريكويريمينتس": "shippinglabel.requirements.parse_requirements",
    "شيبينجلابيل_ريكويريمينتس_ريسولف_سبيسيفيرس": "shippinglabel.requirements.resolve_specifiers",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير": "shippinglabel.requirements.RequirementsManager",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_احذف_ليبراري_ريكويريمينتس": "shippinglabel.requirements.RequirementsManager.remove_library_requirements",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_اكتب_ريكويريمينتس": "shippinglabel.requirements.RequirementsManager.write_requirements",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_بريب_ريق_ملف": "shippinglabel.requirements.RequirementsManager.prep_req_file",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_جلب_تارجيت_ريكويريمينت_ناميس": "shippinglabel.requirements.RequirementsManager.get_target_requirement_names",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_شغّل": "shippinglabel.requirements.RequirementsManager.run",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_كومبيل_تارجيت_ريكويريمينتس": "shippinglabel.requirements.RequirementsManager.compile_target_requirements",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_ميرج_ريكويريمينتس": "shippinglabel.requirements.RequirementsManager.merge_requirements",
    "شيبينجلابيل_ريكويريمينتس_ريكويريمينتس_ماناجير_نورماليز": "shippinglabel.requirements.RequirementsManager.normalize",
    "شيبينجلابيل_ريكويريمينتس_قائمة_ريكويريمينتس": "shippinglabel.requirements.list_requirements",
    "شيبينجلابيل_ريكويريمينتس_كومبارابل_ريكويريمينت": "shippinglabel.requirements.ComparableRequirement",
    "شيبينجلابيل_ريكويريمينتس_كومبين_ريكويريمينتس": "shippinglabel.requirements.combine_requirements",
    "شيبينجلابيل_ريكويريمينتس_ماركير_ينفيرونمينت": "shippinglabel.requirements.marker_environment",
    "شيبينجلابيل_سديست_بارس_سديست_فيلينام": "shippinglabel.sdist.parse_sdist_filename",
    "شيبينجلابيل_سديست_بارسيد_سديست_فيلينام": "shippinglabel.sdist.ParsedSdistFilename",
    "شيبينجلابيل_سديست_نوت_ان_سديست_خطأ": "shippinglabel.sdist.NotAnSdistError",
    "شيبينجلابيل_كلاسيفيرس_فاليدات_كلاسيفيرس": "shippinglabel.classifiers.validate_classifiers",
    "شيبينجلابيل_كلاسيفيرس_كلاسيفيرس_فروم_ريكويريمينتس": "shippinglabel.classifiers.classifiers_from_requirements",
    "شيبينجلابيل_نو_بر_فيرسيونس": "shippinglabel.no_pre_versions",
    "شيبينجلابيل_نو_ديف_فيرسيونس": "shippinglabel.no_dev_versions",
    "شيبينجلابيل_نورماليز": "shippinglabel.normalize",
    "شيبينجلابيل_نورماليز_كيب_دوت": "shippinglabel.normalize_keep_dot",
}

SHIPPINGLABEL_CONSTS = {
    "شيبينجلابيل_تشيكسوم_TYPE_تشيكينج": "shippinglabel.checksum.TYPE_CHECKING",
}

IMPORT_MODULES = ['shippinglabel', 'shippinglabel.checksum', 'shippinglabel.classifiers', 'shippinglabel.requirements', 'shippinglabel.sdist']
IMPORT_CHECK = r"(?<![\w.])(?:shippinglabel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHIPPINGLABEL_HELP = [
    "# shippinglabel - مكتبة shippinglabel للغة APL",
]

_SHIPPINGLABEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shippinglabel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHIPPINGLABEL_CONSTS:
        return SHIPPINGLABEL_CONSTS[word]
    if word in SHIPPINGLABEL_FUNCS:
        return SHIPPINGLABEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHIPPINGLABEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHIPPINGLABEL_TOKEN.sub(_shippinglabel_replace, text)
