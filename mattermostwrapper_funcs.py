"""مولّد تلقائياً — مكتبة mattermostwrapper لـ APL.

مكتبة mattermostwrapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mattermostwrapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATTERMOSTWRAPPER_FUNCS = {
    "ماتيرموستورابير_غلاف_ماتيرموست_API": "mattermostwrapper.wrapper.MattermostAPI",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_بوست": "mattermostwrapper.wrapper.MattermostAPI.post",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_بوست_تشانيل": "mattermostwrapper.wrapper.MattermostAPI.post_channel",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب": "mattermostwrapper.wrapper.MattermostAPI.get",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب_تشانيل_ليستينج": "mattermostwrapper.wrapper.MattermostAPI.get_channel_listing",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب_تيم_ميمبيرس": "mattermostwrapper.wrapper.MattermostAPI.get_team_members",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب_تيم_يد": "mattermostwrapper.wrapper.MattermostAPI.get_team_id",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب_تيمس": "mattermostwrapper.wrapper.MattermostAPI.get_teams",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_جلب_وسيرنام_فروم_يد": "mattermostwrapper.wrapper.MattermostAPI.get_username_from_id",
    "ماتيرموستورابير_غلاف_ماتيرموست_API_لوجين": "mattermostwrapper.wrapper.MattermostAPI.login",
}

MATTERMOSTWRAPPER_CONSTS = {
}

IMPORT_MODULES = ['mattermostwrapper', 'mattermostwrapper.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:mattermostwrapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATTERMOSTWRAPPER_HELP = [
    "# mattermostwrapper - مكتبة mattermostwrapper للغة APL",
]

_MATTERMOSTWRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mattermostwrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATTERMOSTWRAPPER_CONSTS:
        return MATTERMOSTWRAPPER_CONSTS[word]
    if word in MATTERMOSTWRAPPER_FUNCS:
        return MATTERMOSTWRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATTERMOSTWRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATTERMOSTWRAPPER_TOKEN.sub(_mattermostwrapper_replace, text)
