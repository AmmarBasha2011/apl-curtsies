"""مولّد تلقائياً — مكتبة curtsies لـ APL.

مكتبة curtsies للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية curtsies، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CURTSIES_FUNCS = {
    "كورتسيس_تيرمفورماتكونستانتس_تسلسل": "curtsies.termformatconstants.seq",
    "كورتسيس_تيرمهيلبيرس_تيرمود": "curtsies.termhelpers.Termmode",
    "كورتسيس_تيرمهيلبيرس_كبريك": "curtsies.termhelpers.Cbreak",
    "كورتسيس_تيرمهيلبيرس_نونبلوكينج": "curtsies.termhelpers.Nonblocking",
    "كورتسيس_فورماتسترينج_بارس_ارجس": "curtsies.formatstring.parse_args",
    "كورتسيس_فورماتسترينج_ستابل_فورمات_قاموس": "curtsies.formatstring.stable_format_dict",
    "كورتسيس_فورماتسترينج_فروزين_اتريبوتيس": "curtsies.formatstring.FrozenAttributes",
    "كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_احذف": "curtsies.formatstring.FrozenAttributes.remove",
    "كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_حدّث": "curtsies.formatstring.FrozenAttributes.update",
    "كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_مدّد": "curtsies.formatstring.FrozenAttributes.extend",
    "كورتسيس_فورماتسترينج_فمت_نص": "curtsies.formatstring.FmtStr",
    "كورتسيس_فورماتسترينج_فمت_نص_ألحق": "curtsies.formatstring.FmtStr.append",
    "كورتسيس_فورماتسترينج_فمت_نص_اربط": "curtsies.formatstring.FmtStr.join",
    "كورتسيس_فورماتسترينج_فمت_نص_انسخ": "curtsies.formatstring.FmtStr.copy",
    "كورتسيس_فورماتسترينج_فمت_نص_انسخ_ويث_جديد_اتس": "curtsies.formatstring.FmtStr.copy_with_new_atts",
    "كورتسيس_فورماتسترينج_فمت_نص_انسخ_ويث_جديد_نص": "curtsies.formatstring.FmtStr.copy_with_new_str",
    "كورتسيس_فورماتسترينج_فمت_نص_جديد_ويث_اتس_ريموفيد": "curtsies.formatstring.FmtStr.new_with_atts_removed",
    "كورتسيس_فورماتسترينج_فمت_نص_رجوست": "curtsies.formatstring.FmtStr.rjust",
    "كورتسيس_فورماتسترينج_فمت_نص_سبليتلينيس": "curtsies.formatstring.FmtStr.splitlines",
    "كورتسيس_فورماتسترينج_فمت_نص_سبليك": "curtsies.formatstring.FmtStr.splice",
    "كورتسيس_فورماتسترينج_فمت_نص_سيتسليك_ويث_طول": "curtsies.formatstring.FmtStr.setslice_with_length",
    "كورتسيس_فورماتسترينج_فمت_نص_سيتيتيم": "curtsies.formatstring.FmtStr.setitem",
    "كورتسيس_فورماتسترينج_فمت_نص_فروم_نص": "curtsies.formatstring.FmtStr.from_str",
    "كورتسيس_فورماتسترينج_فمت_نص_قسّم": "curtsies.formatstring.FmtStr.split",
    "كورتسيس_فورماتسترينج_فمت_نص_لجوست": "curtsies.formatstring.FmtStr.ljust",
    "كورتسيس_فورماتسترينج_فمت_نص_ويدث_اوار_سبليتلينيس": "curtsies.formatstring.FmtStr.width_aware_splitlines",
    "كورتسيس_فورماتسترينج_فمت_نص_ويدث_اوار_شريحة": "curtsies.formatstring.FmtStr.width_aware_slice",
    "كورتسيس_فورماتسترينج_فمت_نص_ويدث_عند_وفسيت": "curtsies.formatstring.FmtStr.width_at_offset",
    "كورتسيس_فورماتسترينج_فمتستر": "curtsies.formatstring.fmtstr",
    "كورتسيس_فورماتسترينج_لينيسبليت": "curtsies.formatstring.linesplit",
    "كورتسيس_فورماتسترينج_مقطع": "curtsies.formatstring.Chunk",
    "كورتسيس_فورماتسترينج_مقطع_ريبر_جزء": "curtsies.formatstring.Chunk.repr_part",
    "كورتسيس_فورماتسترينج_مقطع_سبليتير": "curtsies.formatstring.Chunk.splitter",
    "كورتسيس_فورماتسترينج_مقطع_سبليتير_2": "curtsies.formatstring.ChunkSplitter",
    "كورتسيس_فورماتسترينج_مقطع_سبليتير_ريكويست": "curtsies.formatstring.ChunkSplitter.request",
    "كورتسيس_فورماتسترينج_مقطع_سبليتير_رينيت": "curtsies.formatstring.ChunkSplitter.reinit",
    "كورتسيس_فورماتسترينج_مقطع_كولور_نص": "curtsies.formatstring.Chunk.color_str",
    "كورتسيس_فورماتسترينج_نورماليز_شريحة": "curtsies.formatstring.normalize_slice",
    "كورتسيس_فورماتسترينج_ويدث_اوار_شريحة": "curtsies.formatstring.width_aware_slice",
    "كورتسيس_فورماتسترينج_ينتيرفال_وفيرلاب": "curtsies.formatstring.interval_overlap",
    "كورتسيس_فورماتسترينجاري_FS_اري": "curtsies.formatstringarray.FSArray",
    "كورتسيس_فورماتسترينجاري_FS_اري_دومب_ديسبلي": "curtsies.formatstringarray.FSArray.dumb_display",
    "كورتسيس_فورماتسترينجاري_FS_اري_ديف": "curtsies.formatstringarray.FSArray.diff",
    "كورتسيس_فورماتسترينجاري_اسيرت_FS_اريس_يكوال": "curtsies.formatstringarray.assertFSArraysEqual",
    "كورتسيس_فورماتسترينجاري_اسيرت_FS_اريس_يكوال_يجنورينج_فورماتينج": "curtsies.formatstringarray.assertFSArraysEqualIgnoringFormatting",
    "كورتسيس_فورماتسترينجاري_سليسيسيز": "curtsies.formatstringarray.slicesize",
    "كورتسيس_فورماتسترينجاري_سيمبل_فورمات": "curtsies.formatstringarray.simple_format",
    "كورتسيس_فورماتسترينجاري_فساري": "curtsies.formatstringarray.fsarray",
    "كورتسيس_كونفيجفيل_كيناميس_مفتاح_طبّق": "curtsies.configfile_keynames.KeyMap",
    "كورتسيس_نافذة_أساس_نافذة": "curtsies.window.BaseWindow",
    "كورتسيس_نافذة_أساس_نافذة_اري_فروم_نص": "curtsies.window.BaseWindow.array_from_text",
    "كورتسيس_نافذة_أساس_نافذة_اري_فروم_نص_رك": "curtsies.window.BaseWindow.array_from_text_rc",
    "كورتسيس_نافذة_أساس_نافذة_اكتب": "curtsies.window.BaseWindow.write",
    "كورتسيس_نافذة_أساس_نافذة_جلب_تيرم_هو": "curtsies.window.BaseWindow.get_term_hw",
    "كورتسيس_نافذة_أساس_نافذة_ريندير_إلى_تيرمينال": "curtsies.window.BaseWindow.render_to_terminal",
    "كورتسيس_نافذة_أساس_نافذة_سكرول_دون": "curtsies.window.BaseWindow.scroll_down",
    "كورتسيس_نافذة_أساس_نافذة_عند_تيرمينال_حجم_تشانج": "curtsies.window.BaseWindow.on_terminal_size_change",
    "كورتسيس_نافذة_أساس_نافذة_فمتستر_إلى_ستداوت_كسفورم": "curtsies.window.BaseWindow.fmtstr_to_stdout_xform",
    "كورتسيس_نافذة_ديمو": "curtsies.window.demo",
    "كورتسيس_نافذة_فولسكرين_نافذة": "curtsies.window.FullscreenWindow",
    "كورتسيس_نافذة_فولسكرين_نافذة_ريندير_إلى_تيرمينال": "curtsies.window.FullscreenWindow.render_to_terminal",
    "كورتسيس_نافذة_كورسور_اوار_نافذة": "curtsies.window.CursorAwareWindow",
    "كورتسيس_نافذة_كورسور_اوار_نافذة_جلب_كورسور_بوسيتيون": "curtsies.window.CursorAwareWindow.get_cursor_position",
    "كورتسيس_نافذة_كورسور_اوار_نافذة_جلب_كورسور_فيرتيكال_ديف": "curtsies.window.CursorAwareWindow.get_cursor_vertical_diff",
    "كورتسيس_نافذة_كورسور_اوار_نافذة_ريندير_إلى_تيرمينال": "curtsies.window.CursorAwareWindow.render_to_terminal",
    "كورتسيس_نافذة_مين": "curtsies.window.main",
    "كورتسيس_يسكسيقبارس_احذف_انسي": "curtsies.escseqparse.remove_ansi",
    "كورتسيس_يسكسيقبارس_بارس": "curtsies.escseqparse.parse",
    "كورتسيس_يسكسيقبارس_بيل_وف_يسك_كود": "curtsies.escseqparse.peel_off_esc_code",
    "كورتسيس_يسكسيقبارس_توكين_نوع": "curtsies.escseqparse.token_type",
    "كورتسيس_يفينتس_ب_يفينت": "curtsies.events.pp_event",
    "كورتسيس_يفينتس_باست_يفينت": "curtsies.events.PasteEvent",
    "كورتسيس_يفينتس_تري_مفاتيح": "curtsies.events.try_keys",
    "كورتسيس_يفينتس_جلب_مفتاح": "curtsies.events.get_key",
    "كورتسيس_يفينتس_ديكودابل": "curtsies.events.decodable",
    "كورتسيس_يفينتس_ستشيدوليد_يفينت": "curtsies.events.ScheduledEvent",
    "كورتسيس_يفينتس_سيج_صحيح_يفينت": "curtsies.events.SigIntEvent",
    "كورتسيس_يفينتس_كاولد_بي_ونفينيشيد_حرف": "curtsies.events.could_be_unfinished_char",
    "كورتسيس_يفينتس_كاولد_بي_ونفينيشيد_وتف_8": "curtsies.events.could_be_unfinished_utf8",
    "كورتسيس_يفينتس_كورتسيس_اسم": "curtsies.events.curtsies_name",
    "كورتسيس_يفينتس_كيناميس": "curtsies.events.Keynames",
    "كورتسيس_يفينتس_نافذة_تشانج_يفينت": "curtsies.events.WindowChangeEvent",
    "كورتسيس_يفينتس_يفينت": "curtsies.events.Event",
    "كورتسيس_ينبوت_جيتبريفيريدينكودينج": "curtsies.input.getpreferredencoding",
    "كورتسيس_ينبوت_ريبلاسيد_سيج_صحيح_هاندلير": "curtsies.input.ReplacedSigIntHandler",
    "كورتسيس_ينبوت_مين": "curtsies.input.main",
    "كورتسيس_ينبوت_هل_مين_ثريد": "curtsies.input.is_main_thread",
    "كورتسيس_ينبوت_ينبوت": "curtsies.input.Input",
    "كورتسيس_ينبوت_ينبوت_ثريدساف_يفينت_تريجير": "curtsies.input.Input.threadsafe_event_trigger",
    "كورتسيس_ينبوت_ينبوت_ستشيدوليد_يفينت_تريجير": "curtsies.input.Input.scheduled_event_trigger",
    "كورتسيس_ينبوت_ينبوت_سيجينت_هاندلير": "curtsies.input.Input.sigint_handler",
    "كورتسيس_ينبوت_ينبوت_سيند": "curtsies.input.Input.send",
    "كورتسيس_ينبوت_ينبوت_فيلينو": "curtsies.input.Input.fileno",
    "كورتسيس_ينبوت_ينبوت_ونجيت_بايتات": "curtsies.input.Input.unget_bytes",
    "كورتسيس_ينبوت_ينبوت_يفينت_تريجير": "curtsies.input.Input.event_trigger",
}

CURTSIES_CONSTS = {
    "كورتسيس_تيرمفورماتكونستانتس_RESET_ALL": "curtsies.termformatconstants.RESET_ALL",
    "كورتسيس_تيرمفورماتكونستانتس_RESET_BG": "curtsies.termformatconstants.RESET_BG",
    "كورتسيس_تيرمفورماتكونستانتس_RESET_FG": "curtsies.termformatconstants.RESET_FG",
    "كورتسيس_فورماتسترينج_RESET_ALL": "curtsies.formatstring.RESET_ALL",
    "كورتسيس_فورماتسترينج_RESET_BG": "curtsies.formatstring.RESET_BG",
    "كورتسيس_فورماتسترينج_RESET_FG": "curtsies.formatstring.RESET_FG",
    "كورتسيس_يسكسيقبارس_RESET_ALL": "curtsies.escseqparse.RESET_ALL",
    "كورتسيس_يسكسيقبارس_RESET_BG": "curtsies.escseqparse.RESET_BG",
    "كورتسيس_يسكسيقبارس_RESET_FG": "curtsies.escseqparse.RESET_FG",
    "كورتسيس_يفينتس_MAX_كيبريس_SIZE": "curtsies.events.MAX_KEYPRESS_SIZE",
    "كورتسيس_ينبوت_READ_SIZE": "curtsies.input.READ_SIZE",
}

IMPORT_MODULES = ['curtsies', 'curtsies.configfile_keynames', 'curtsies.escseqparse', 'curtsies.events', 'curtsies.formatstring', 'curtsies.formatstringarray', 'curtsies.input', 'curtsies.termformatconstants', 'curtsies.termhelpers', 'curtsies.window']
IMPORT_CHECK = r"(?<![\w.])(?:curtsies)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CURTSIES_HELP = [
    "# curtsies - مكتبة curtsies للغة APL",
]

_CURTSIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _curtsies_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CURTSIES_CONSTS:
        return CURTSIES_CONSTS[word]
    if word in CURTSIES_FUNCS:
        return CURTSIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CURTSIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CURTSIES_TOKEN.sub(_curtsies_replace, text)
