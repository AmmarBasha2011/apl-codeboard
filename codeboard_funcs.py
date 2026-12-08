"""مولّد تلقائياً — مكتبة codeboard لـ APL.

مكتبة codeboard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codeboard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEBOARD_FUNCS = {
    "كوديبورد_T": "codeboard.T",
    "كوديبورد_بريبروسيس_ارجف": "codeboard.preprocess_argv",
    "كوديبورد_جد_ريبو": "codeboard.find_repo",
    "كوديبورد_ديتيكت_ريموت_نوع": "codeboard.detect_remote_type",
    "كوديبورد_ديتيكت_لانجواج": "codeboard.detect_language",
    "كوديبورد_ديتيكت_لانجواج_ديتيل": "codeboard.detect_language_detail",
    "كوديبورد_رتّب_ريبوس": "codeboard.sort_repos",
    "كوديبورد_ريكوير_جيتنيكسوس": "codeboard.require_gitnexus",
    "كوديبورد_ريكوير_لازيجيت": "codeboard.require_lazygit",
    "كوديبورد_ريلاتيف_وقت": "codeboard.relative_time",
    "كوديبورد_سكان_ريبو": "codeboard.scan_repo",
    "كوديبورد_سكان_كل": "codeboard.scan_all",
    "كوديبورد_شغّل_جيت": "codeboard.run_git",
    "كوديبورد_شغّل_جيتنيكسوس": "codeboard.run_gitnexus",
    "كوديبورد_قائمة_جيت_ريبوس": "codeboard.list_git_repos",
    "كوديبورد_كمد_إحصاءات": "codeboard.cmd_stats",
    "كوديبورد_كمد_إعداد": "codeboard.cmd_config",
    "كوديبورد_كمد_افتح": "codeboard.cmd_open",
    "كوديبورد_كمد_اكتيفيتي": "codeboard.cmd_activity",
    "كوديبورد_كمد_بوش": "codeboard.cmd_push",
    "كوديبورد_كمد_بول": "codeboard.cmd_pull",
    "كوديبورد_كمد_جراف": "codeboard.cmd_graph",
    "كوديبورد_كمد_جراف_ديبس": "codeboard.cmd_graph_deps",
    "كوديبورد_كمد_جراف_ريبورت": "codeboard.cmd_graph_report",
    "كوديبورد_كمد_جراف_فهرس": "codeboard.cmd_graph_index",
    "كوديبورد_كمد_جراف_كومونيتي": "codeboard.cmd_graph_community",
    "كوديبورد_كمد_جراف_كويري": "codeboard.cmd_graph_query",
    "كوديبورد_كمد_جراف_مودوليس": "codeboard.cmd_graph_modules",
    "كوديبورد_كمد_جراف_هوبس": "codeboard.cmd_graph_hubs",
    "كوديبورد_كمد_جراف_هيرارتشي": "codeboard.cmd_graph_hierarchy",
    "كوديبورد_كمد_جراف_وفيرفيو": "codeboard.cmd_graph_overview",
    "كوديبورد_كمد_جريب": "codeboard.cmd_grep",
    "كوديبورد_كمد_داشبورد": "codeboard.cmd_dashboard",
    "كوديبورد_كمد_دوك": "codeboard.cmd_doc",
    "كوديبورد_كمد_ديتيل": "codeboard.cmd_detail",
    "كوديبورد_كمد_ديرتي": "codeboard.cmd_dirty",
    "كوديبورد_كمد_ستاش": "codeboard.cmd_stash",
    "كوديبورد_كمد_كومبليتيونس": "codeboard.cmd_completions",
    "كوديبورد_كمد_كوميت": "codeboard.cmd_commit",
    "كوديبورد_كمد_مكب": "codeboard.cmd_mcp",
    "كوديبورد_كمد_هيلث": "codeboard.cmd_health",
    "كوديبورد_كمد_يتش": "codeboard.cmd_each",
    "كوديبورد_مين": "codeboard.main",
    "كوديبورد_هل_جراف_ينديكسيد": "codeboard.is_graph_indexed",
}

CODEBOARD_CONSTS = {
    "كوديبورد_SCAN_سكريبت_BASE": "codeboard.SCAN_SCRIPT_BASE",
    "كوديبورد_SCAN_سكريبت_FULL": "codeboard.SCAN_SCRIPT_FULL",
    "كوديبورد_جيتنيكسوس_BIN": "codeboard.GITNEXUS_BIN",
}

IMPORT_MODULES = ['codeboard']
IMPORT_CHECK = r"(?<![\w.])(?:codeboard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEBOARD_HELP = [
    "# codeboard - مكتبة codeboard للغة APL",
]

_CODEBOARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codeboard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEBOARD_CONSTS:
        return CODEBOARD_CONSTS[word]
    if word in CODEBOARD_FUNCS:
        return CODEBOARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEBOARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEBOARD_TOKEN.sub(_codeboard_replace, text)
