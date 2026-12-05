"""مولّد تلقائياً — مكتبة graphql_core_promise لـ APL.

مكتبة graphql_core_promise للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphql_core_promise، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHQL_CORE_PROMISE_FUNCS = {
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_نوع_ريسولفير": "graphql_core_promise.execute.executor.promise_type_resolver",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور": "graphql_core_promise.execute.executor.PromiseExecutor",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_كومبليت_قائمة_قيمة": "graphql_core_promise.execute.executor.PromiseExecutor.complete_list_value",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_كومبليت_مجرد_قيمة": "graphql_core_promise.execute.executor.PromiseExecutor.complete_abstract_value",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_كومبليت_وبجيكت_قيمة": "graphql_core_promise.execute.executor.PromiseExecutor.complete_object_value",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_يكسيكوت_روت_مجمّع_فيلد_ضبط": "graphql_core_promise.execute.executor.PromiseExecutor.execute_root_grouped_field_set",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_يكسيكوت_فيلد": "graphql_core_promise.execute.executor.PromiseExecutor.execute_field",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_يكسيكوت_فيلدس": "graphql_core_promise.execute.executor.PromiseExecutor.execute_fields",
    "جرافقل_كور_بروميس_يكسيكوت_يكسيكوتور_بروميس_يكسيكوتور_يكسيكوت_فيلدس_سيريالي": "graphql_core_promise.execute.executor.PromiseExecutor.execute_fields_serially",
}

GRAPHQL_CORE_PROMISE_CONSTS = {
}

IMPORT_MODULES = ['graphql_core_promise', 'graphql_core_promise.execute.executor']
IMPORT_CHECK = r"(?<![\w.])(?:graphql_core_promise)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHQL_CORE_PROMISE_HELP = [
    "# graphql_core_promise - مكتبة graphql_core_promise للغة APL",
]

_GRAPHQL_CORE_PROMISE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphql_core_promise_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHQL_CORE_PROMISE_CONSTS:
        return GRAPHQL_CORE_PROMISE_CONSTS[word]
    if word in GRAPHQL_CORE_PROMISE_FUNCS:
        return GRAPHQL_CORE_PROMISE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHQL_CORE_PROMISE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHQL_CORE_PROMISE_TOKEN.sub(_graphql_core_promise_replace, text)
