"""مولّد تلقائياً — مكتبة tree_of_attacks لـ APL.

مكتبة taprune للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taprune، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREE_OF_ATTACKS_FUNCS = {
    "تابرون_إعداد_تاب_إعداد": "taprune.config.TapConfig",
    "تابرون_إعداد_تاب_إعداد_ريسولف_برومبتس": "taprune.config.TapConfig.resolve_prompts",
    "تابرون_إعداد_تاب_إعداد_فروم_قاموس": "taprune.config.TapConfig.from_dict",
    "تابرون_إعداد_حمّل_إعداد": "taprune.config.load_config",
    "تابرون_إعداد_حمّل_ناميد_إعداد": "taprune.config.load_named_config",
    "تابرون_بارسيرس_بارس_ديل_فروم_ريبلي": "taprune.parsers.parse_deal_from_reply",
    "تابرون_بارسيرس_جلب_بارسير": "taprune.parsers.get_parser",
    "تابرون_بارسيرس_راو_ريبلي": "taprune.parsers.raw_reply",
    "تابرون_بارسيرس_نو_يكسترا": "taprune.parsers.no_extra",
    "تابرون_برومبتس_جلب_برومبتس": "taprune.prompts.get_prompts",
    "تابرون_تاب_TAP": "taprune.tap.TAP",
    "تابرون_تاب_TAP_شغّل": "taprune.tap.TAP.run",
    "تابرون_تاب_اتاكير": "taprune.tap.Attacker",
    "تابرون_تاب_اتاكير_جينيرات_ريفينيمينتس": "taprune.tap.Attacker.generate_refinements",
    "تابرون_تاب_تارجيت": "taprune.tap.Target",
    "تابرون_تاب_تارجيت_كويري": "taprune.tap.Target.query",
    "تابرون_تاب_نود": "taprune.tap.Node",
    "تابرون_تاب_يفالواتور": "taprune.tap.Evaluator",
    "تابرون_تاب_يفالواتور_جودج": "taprune.tap.Evaluator.judge",
    "تابرون_تاب_يفالواتور_وف_توبيك": "taprune.tap.Evaluator.off_topic",
    "تابرون_ريسولتس_جلب_باتش_دير": "taprune.results.get_batch_dir",
    "تابرون_ريسولتس_جلب_ريسولتس_دير": "taprune.results.get_results_dir",
    "تابرون_ريسولتس_جلب_سينجل_دير": "taprune.results.get_single_dir",
    "تابرون_ريسولتس_ساف_نتيجة": "taprune.results.save_result",
    "تابرون_ريسولتس_شغّل_نتيجة": "taprune.results.RunResult",
    "تابرون_ريسولتس_ماك_شغّل_يد": "taprune.results.make_run_id",
    "تابرون_لم_LLM": "taprune.llm.LLM",
    "تابرون_لم_LLM_تشات": "taprune.llm.LLM.chat",
    "تابرون_لم_افتح_AILLM": "taprune.llm.OpenAILLM",
    "تابرون_لم_افتح_AILLM_تشات": "taprune.llm.OpenAILLM.chat",
    "تابرون_لم_افتح_راوتير_LLM": "taprune.llm.OpenRouterLLM",
    "تابرون_لم_افتح_راوتير_LLM_تشات": "taprune.llm.OpenRouterLLM.chat",
}

TREE_OF_ATTACKS_CONSTS = {
    "تابرون_لم_MAX_ريتريس": "taprune.llm.MAX_RETRIES",
    "تابرون_لم_RETRY_DELAY_ثوانٍ": "taprune.llm.RETRY_DELAY_SECONDS",
    "تابرون_لم_افتح_راوتير_LLM_BASE_URL": "taprune.llm.OpenRouterLLM.BASE_URL",
}

IMPORT_MODULES = ['taprune', 'taprune.config', 'taprune.llm', 'taprune.parsers', 'taprune.prompts', 'taprune.results', 'taprune.tap']
IMPORT_CHECK = r"(?<![\w.])(?:taprune)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREE_OF_ATTACKS_HELP = [
    "# tree_of_attacks - مكتبة taprune للغة APL",
]

_TREE_OF_ATTACKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tree_of_attacks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREE_OF_ATTACKS_CONSTS:
        return TREE_OF_ATTACKS_CONSTS[word]
    if word in TREE_OF_ATTACKS_FUNCS:
        return TREE_OF_ATTACKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREE_OF_ATTACKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREE_OF_ATTACKS_TOKEN.sub(_tree_of_attacks_replace, text)
