"""مولّد تلقائياً — مكتبة minimalmodbus لـ APL.

مكتبة minimalmodbus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minimalmodbus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINIMALMODBUS_FUNCS = {
    "مينيمالمودبوس_سلاف_ديفيك_بوسي_خطأ": "minimalmodbus.SlaveDeviceBusyError",
    "مينيمالمودبوس_سلاف_ريبورتيد_استثناء": "minimalmodbus.SlaveReportedException",
    "مينيمالمودبوس_لوكال_يتشو_خطأ": "minimalmodbus.LocalEchoError",
    "مينيمالمودبوس_ماستير_ريبورتيد_استثناء": "minimalmodbus.MasterReportedException",
    "مينيمالمودبوس_مودبوس_استثناء": "minimalmodbus.ModbusException",
    "مينيمالمودبوس_نو_ريسبونس_خطأ": "minimalmodbus.NoResponseError",
    "مينيمالمودبوس_نيجاتيف_اكنوليدج_خطأ": "minimalmodbus.NegativeAcknowledgeError",
    "مينيمالمودبوس_يليجال_ريكويست_خطأ": "minimalmodbus.IllegalRequestError",
    "مينيمالمودبوس_ينسترومينت": "minimalmodbus.Instrument",
    "مينيمالمودبوس_ينسترومينت_اقرأ_بيت": "minimalmodbus.Instrument.read_bit",
    "مينيمالمودبوس_ينسترومينت_اقرأ_بيتس": "minimalmodbus.Instrument.read_bits",
    "مينيمالمودبوس_ينسترومينت_اقرأ_ريجيستير": "minimalmodbus.Instrument.read_register",
    "مينيمالمودبوس_ينسترومينت_اقرأ_ريجيستيرس": "minimalmodbus.Instrument.read_registers",
    "مينيمالمودبوس_ينسترومينت_اقرأ_عشري": "minimalmodbus.Instrument.read_float",
    "مينيمالمودبوس_ينسترومينت_اقرأ_لونج": "minimalmodbus.Instrument.read_long",
    "مينيمالمودبوس_ينسترومينت_اقرأ_نص": "minimalmodbus.Instrument.read_string",
    "مينيمالمودبوس_ينسترومينت_اكتب_بيت": "minimalmodbus.Instrument.write_bit",
    "مينيمالمودبوس_ينسترومينت_اكتب_بيتس": "minimalmodbus.Instrument.write_bits",
    "مينيمالمودبوس_ينسترومينت_اكتب_ريجيستير": "minimalmodbus.Instrument.write_register",
    "مينيمالمودبوس_ينسترومينت_اكتب_ريجيستيرس": "minimalmodbus.Instrument.write_registers",
    "مينيمالمودبوس_ينسترومينت_اكتب_عشري": "minimalmodbus.Instrument.write_float",
    "مينيمالمودبوس_ينسترومينت_اكتب_لونج": "minimalmodbus.Instrument.write_long",
    "مينيمالمودبوس_ينسترومينت_اكتب_نص": "minimalmodbus.Instrument.write_string",
    "مينيمالمودبوس_ينفاليد_ريسبونس_خطأ": "minimalmodbus.InvalidResponseError",
}

MINIMALMODBUS_CONSTS = {
    "مينيمالمودبوس_MODE_ASCII": "minimalmodbus.MODE_ASCII",
    "مينيمالمودبوس_MODE_RTU": "minimalmodbus.MODE_RTU",
    "مينيمالمودبوس_بيتيوردير_BIG": "minimalmodbus.BYTEORDER_BIG",
    "مينيمالمودبوس_بيتيوردير_BIG_SWAP": "minimalmodbus.BYTEORDER_BIG_SWAP",
    "مينيمالمودبوس_بيتيوردير_ليتل": "minimalmodbus.BYTEORDER_LITTLE",
    "مينيمالمودبوس_بيتيوردير_ليتل_SWAP": "minimalmodbus.BYTEORDER_LITTLE_SWAP",
}

IMPORT_MODULES = ['minimalmodbus']
IMPORT_CHECK = r"(?<![\w.])(?:minimalmodbus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINIMALMODBUS_HELP = [
    "# minimalmodbus - مكتبة minimalmodbus للغة APL",
]

_MINIMALMODBUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minimalmodbus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINIMALMODBUS_CONSTS:
        return MINIMALMODBUS_CONSTS[word]
    if word in MINIMALMODBUS_FUNCS:
        return MINIMALMODBUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINIMALMODBUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINIMALMODBUS_TOKEN.sub(_minimalmodbus_replace, text)
