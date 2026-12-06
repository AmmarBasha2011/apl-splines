"""مولّد تلقائياً — مكتبة splines لـ APL.

مكتبة splines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية splines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPLINES_FUNCS = {
    "سبلينيس_بيرنستين": "splines.Bernstein",
    "سبلينيس_بيرنستين_باسيس": "splines.Bernstein.basis",
    "سبلينيس_بيرنستين_يفالوات": "splines.Bernstein.evaluate",
    "سبلينيس_بيسيويس_مونوتون_كوبيك": "splines.PiecewiseMonotoneCubic",
    "سبلينيس_جديد_جريد_ادابتير": "splines.NewGridAdapter",
    "سبلينيس_جديد_جريد_ادابتير_يفالوات": "splines.NewGridAdapter.evaluate",
    "سبلينيس_طبيعي": "splines.Natural",
    "سبلينيس_كاتمول_روم": "splines.CatmullRom",
    "سبلينيس_كواتيرنيون_باري_جولدمان": "splines.quaternion.BarryGoldman",
    "سبلينيس_كواتيرنيون_باري_جولدمان_يفالوات": "splines.quaternion.BarryGoldman.evaluate",
    "سبلينيس_كواتيرنيون_بيسيويس_سليرب": "splines.quaternion.PiecewiseSlerp",
    "سبلينيس_كواتيرنيون_بيسيويس_سليرب_يفالوات": "splines.quaternion.PiecewiseSlerp.evaluate",
    "سبلينيس_كواتيرنيون_دي_كاستيلجاو": "splines.quaternion.DeCasteljau",
    "سبلينيس_كواتيرنيون_دي_كاستيلجاو_يفالوات": "splines.quaternion.DeCasteljau.evaluate",
    "سبلينيس_كواتيرنيون_سكواد": "splines.quaternion.Squad",
    "سبلينيس_كواتيرنيون_سكواد_يفالوات": "splines.quaternion.Squad.evaluate",
    "سبلينيس_كواتيرنيون_سليرب": "splines.quaternion.slerp",
    "سبلينيس_كواتيرنيون_كاتمول_روم": "splines.quaternion.CatmullRom",
    "سبلينيس_كواتيرنيون_كانونيكاليزيد": "splines.quaternion.canonicalized",
    "سبلينيس_كواتيرنيون_كواتيرنيون": "splines.quaternion.Quaternion",
    "سبلينيس_كواتيرنيون_كواتيرنيون_دوت": "splines.quaternion.Quaternion.dot",
    "سبلينيس_كواتيرنيون_كواتيرنيون_كونجوجات": "splines.quaternion.Quaternion.conjugate",
    "سبلينيس_كواتيرنيون_كواتيرنيون_نورماليزيد": "splines.quaternion.Quaternion.normalized",
    "سبلينيس_كواتيرنيون_كوتشانيك_بارتيلس": "splines.quaternion.KochanekBartels",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون": "splines.quaternion.UnitQuaternion",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_دوّر_فيكتور": "splines.quaternion.UnitQuaternion.rotate_vector",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_روتاتيون_إلى": "splines.quaternion.UnitQuaternion.rotation_to",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_سجل_طبّق": "splines.quaternion.UnitQuaternion.log_map",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_فروم_اكسيس_انجل": "splines.quaternion.UnitQuaternion.from_axis_angle",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_فروم_ونيت_كسيزو": "splines.quaternion.UnitQuaternion.from_unit_xyzw",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_يكسب_طبّق": "splines.quaternion.UnitQuaternion.exp_map",
    "سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_ينفيرس": "splines.quaternion.UnitQuaternion.inverse",
    "سبلينيس_كوبيك_هيرميت": "splines.CubicHermite",
    "سبلينيس_كوتشانيك_بارتيلس": "splines.KochanekBartels",
    "سبلينيس_مونوتون_كوبيك": "splines.MonotoneCubic",
    "سبلينيس_مونوتون_كوبيك_جلب_وقت": "splines.MonotoneCubic.get_time",
    "سبلينيس_مونوميال": "splines.Monomial",
    "سبلينيس_مونوميال_يفالوات": "splines.Monomial.evaluate",
    "سبلينيس_ونيت_سبيد_ادابتير": "splines.UnitSpeedAdapter",
    "سبلينيس_ونيت_سبيد_ادابتير_يفالوات": "splines.UnitSpeedAdapter.evaluate",
}

SPLINES_CONSTS = {
}

IMPORT_MODULES = ['splines', 'splines.quaternion']
IMPORT_CHECK = r"(?<![\w.])(?:splines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPLINES_HELP = [
    "# splines - مكتبة splines للغة APL",
]

_SPLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _splines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPLINES_CONSTS:
        return SPLINES_CONSTS[word]
    if word in SPLINES_FUNCS:
        return SPLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPLINES_TOKEN.sub(_splines_replace, text)
