"""مولّد تلقائياً — مكتبة flake8_class_attributes_order لـ APL.

مكتبة flake8_class_attributes_order للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_class_attributes_order، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_CLASS_ATTRIBUTES_ORDER_FUNCS = {
    "فلاك_8_كلاس_اتريبوتيس_وردير_تشيكير_كلاس_اتريبوتيس_وردير_تشيكير": "flake8_class_attributes_order.checker.ClassAttributesOrderChecker",
    "فلاك_8_كلاس_اتريبوتيس_وردير_تشيكير_كلاس_اتريبوتيس_وردير_تشيكير_أضف_خيارات": "flake8_class_attributes_order.checker.ClassAttributesOrderChecker.add_options",
    "فلاك_8_كلاس_اتريبوتيس_وردير_تشيكير_كلاس_اتريبوتيس_وردير_تشيكير_بارس_خيارات": "flake8_class_attributes_order.checker.ClassAttributesOrderChecker.parse_options",
    "فلاك_8_كلاس_اتريبوتيس_وردير_تشيكير_كلاس_اتريبوتيس_وردير_تشيكير_شغّل": "flake8_class_attributes_order.checker.ClassAttributesOrderChecker.run",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_اسيغمينت_نوع": "flake8_class_attributes_order.model_parts_info.get_assighment_type",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_فونكديف_نوع": "flake8_class_attributes_order.model_parts_info.get_funcdef_type",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_فونكديف_نوع_حسب_مزخرف_معلومات": "flake8_class_attributes_order.model_parts_info.get_funcdef_type_by_decorator_info",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_فونكديف_نوع_حسب_نود_اسم": "flake8_class_attributes_order.model_parts_info.get_funcdef_type_by_node_name",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_موديل_أجزاء_معلومات": "flake8_class_attributes_order.model_parts_info.get_model_parts_info",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_جلب_موديل_نود_نوع": "flake8_class_attributes_order.model_parts_info.get_model_node_type",
    "فلاك_8_كلاس_اتريبوتيس_وردير_موديل_أجزاء_معلومات_هل_كابس_قفل_نص": "flake8_class_attributes_order.model_parts_info.is_caps_lock_str",
    "فلاك_8_كلاس_اتريبوتيس_وردير_نود_نوع_ويغتس_جلب_نود_ويغتس": "flake8_class_attributes_order.node_type_weights.get_node_weights",
    "فلاك_8_كلاس_اتريبوتيس_وردير_ورديرينج_يرورس_جلب_اسم_فور_فيلد_نود_نوع": "flake8_class_attributes_order.ordering_errors.get_name_for_field_node_type",
    "فلاك_8_كلاس_اتريبوتيس_وردير_ورديرينج_يرورس_جلب_نود_اسم": "flake8_class_attributes_order.ordering_errors.get_node_name",
    "فلاك_8_كلاس_اتريبوتيس_وردير_ورديرينج_يرورس_جلب_ورديرينج_يرورس": "flake8_class_attributes_order.ordering_errors.get_ordering_errors",
}

FLAKE8_CLASS_ATTRIBUTES_ORDER_CONSTS = {
}

IMPORT_MODULES = ['flake8_class_attributes_order', 'flake8_class_attributes_order.checker', 'flake8_class_attributes_order.model_parts_info', 'flake8_class_attributes_order.node_type_weights', 'flake8_class_attributes_order.ordering_errors']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_class_attributes_order)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_CLASS_ATTRIBUTES_ORDER_HELP = [
    "# flake8_class_attributes_order - مكتبة flake8_class_attributes_order للغة APL",
]

_FLAKE8_CLASS_ATTRIBUTES_ORDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_class_attributes_order_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_CLASS_ATTRIBUTES_ORDER_CONSTS:
        return FLAKE8_CLASS_ATTRIBUTES_ORDER_CONSTS[word]
    if word in FLAKE8_CLASS_ATTRIBUTES_ORDER_FUNCS:
        return FLAKE8_CLASS_ATTRIBUTES_ORDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_CLASS_ATTRIBUTES_ORDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_CLASS_ATTRIBUTES_ORDER_TOKEN.sub(_flake8_class_attributes_order_replace, text)
