"""مولّد تلقائياً — مكتبة langchain_mistralai لـ APL.

مكتبة langchain_mistralai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_mistralai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_MISTRALAI_FUNCS = {
    "لانجتشين_ميسترالي_تشات_موديلس_اكومبليتيون_ويث_إعادة_محاولة": "langchain_mistralai.chat_models.acompletion_with_retry",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI": "langchain_mistralai.chat_models.ChatMistralAI",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_بويلد_يكسترا": "langchain_mistralai.chat_models.ChatMistralAI.build_extra",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_بيند_تولس": "langchain_mistralai.chat_models.ChatMistralAI.bind_tools",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_جلب_لك_ناميسباك": "langchain_mistralai.chat_models.ChatMistralAI.get_lc_namespace",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_فاليدات_ينفيرونمينت": "langchain_mistralai.chat_models.ChatMistralAI.validate_environment",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_كومبليتيون_ويث_إعادة_محاولة": "langchain_mistralai.chat_models.ChatMistralAI.completion_with_retry",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_هل_لك_سيرياليزابل": "langchain_mistralai.chat_models.ChatMistralAI.is_lc_serializable",
    "لانجتشين_ميسترالي_تشات_موديلس_تشات_ميسترال_AI_ويث_ستروكتوريد_اوتبوت": "langchain_mistralai.chat_models.ChatMistralAI.with_structured_output",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AIAPI_خطأ": "langchain_mistralai.chat_models.MistralAIAPIError",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AI_اوثينتيكاتيون_خطأ": "langchain_mistralai.chat_models.MistralAIAuthenticationError",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AI_بيرميسيون_دينيد_خطأ": "langchain_mistralai.chat_models.MistralAIPermissionDeniedError",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AI_معدل_حد_خطأ": "langchain_mistralai.chat_models.MistralAIRateLimitError",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AI_موديل_نوت_فاوند_خطأ": "langchain_mistralai.chat_models.MistralAIModelNotFoundError",
    "لانجتشين_ميسترالي_تشات_موديلس_ميسترال_AI_ينفاليد_ريكويست_خطأ": "langchain_mistralai.chat_models.MistralAIInvalidRequestError",
    "لانجتشين_ميسترالي_يمبيدينجس_دومي_توكينيزير": "langchain_mistralai.embeddings.DummyTokenizer",
    "لانجتشين_ميسترالي_يمبيدينجس_دومي_توكينيزير_ينكود_باتش": "langchain_mistralai.embeddings.DummyTokenizer.encode_batch",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس": "langchain_mistralai.embeddings.MistralAIEmbeddings",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_mistralai.embeddings.MistralAIEmbeddings.aembed_documents",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس_ايمبيد_كويري": "langchain_mistralai.embeddings.MistralAIEmbeddings.aembed_query",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس_فاليدات_ينفيرونمينت": "langchain_mistralai.embeddings.MistralAIEmbeddings.validate_environment",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس_يمبيد_دوكومينتس": "langchain_mistralai.embeddings.MistralAIEmbeddings.embed_documents",
    "لانجتشين_ميسترالي_يمبيدينجس_ميسترال_AI_يمبيدينجس_يمبيد_كويري": "langchain_mistralai.embeddings.MistralAIEmbeddings.embed_query",
}

LANGCHAIN_MISTRALAI_CONSTS = {
    "لانجتشين_ميسترالي_تشات_موديلس_TYPE_تشيكينج": "langchain_mistralai.chat_models.TYPE_CHECKING",
    "لانجتشين_ميسترالي_يمبيدينجس_MAX_توكينس": "langchain_mistralai.embeddings.MAX_TOKENS",
}

IMPORT_MODULES = ['langchain_mistralai', 'langchain_mistralai.chat_models', 'langchain_mistralai.embeddings']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_mistralai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_MISTRALAI_HELP = [
    "# langchain_mistralai - مكتبة langchain_mistralai للغة APL",
]

_LANGCHAIN_MISTRALAI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_mistralai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_MISTRALAI_CONSTS:
        return LANGCHAIN_MISTRALAI_CONSTS[word]
    if word in LANGCHAIN_MISTRALAI_FUNCS:
        return LANGCHAIN_MISTRALAI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_MISTRALAI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_MISTRALAI_TOKEN.sub(_langchain_mistralai_replace, text)
