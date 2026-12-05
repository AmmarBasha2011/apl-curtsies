# مكتبة curtsies للغة APL

مكتبة curtsies للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `curtsies`.

## التثبيت

```
عمار مكتبة تحميل curtsies
```

أو من داخل مشروعك:

```apl
استورد curtsies
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `curtsies`، فلازم تكون متسطبة:

```
pip install curtsies
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 95، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كورتسيس_تيرمفورماتكونستانتس_تسلسل` | `curtsies.termformatconstants.seq` | دالة |
| `كورتسيس_تيرمهيلبيرس_تيرمود` | `curtsies.termhelpers.Termmode` | دالة |
| `كورتسيس_تيرمهيلبيرس_كبريك` | `curtsies.termhelpers.Cbreak` | دالة |
| `كورتسيس_تيرمهيلبيرس_نونبلوكينج` | `curtsies.termhelpers.Nonblocking` | دالة |
| `كورتسيس_فورماتسترينج_بارس_ارجس` | `curtsies.formatstring.parse_args` | دالة |
| `كورتسيس_فورماتسترينج_ستابل_فورمات_قاموس` | `curtsies.formatstring.stable_format_dict` | دالة |
| `كورتسيس_فورماتسترينج_فروزين_اتريبوتيس` | `curtsies.formatstring.FrozenAttributes` | دالة |
| `كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_احذف` | `curtsies.formatstring.FrozenAttributes.remove` | دالة |
| `كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_حدّث` | `curtsies.formatstring.FrozenAttributes.update` | دالة |
| `كورتسيس_فورماتسترينج_فروزين_اتريبوتيس_مدّد` | `curtsies.formatstring.FrozenAttributes.extend` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص` | `curtsies.formatstring.FmtStr` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_ألحق` | `curtsies.formatstring.FmtStr.append` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_اربط` | `curtsies.formatstring.FmtStr.join` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_انسخ` | `curtsies.formatstring.FmtStr.copy` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_انسخ_ويث_جديد_اتس` | `curtsies.formatstring.FmtStr.copy_with_new_atts` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_انسخ_ويث_جديد_نص` | `curtsies.formatstring.FmtStr.copy_with_new_str` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_جديد_ويث_اتس_ريموفيد` | `curtsies.formatstring.FmtStr.new_with_atts_removed` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_رجوست` | `curtsies.formatstring.FmtStr.rjust` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_سبليتلينيس` | `curtsies.formatstring.FmtStr.splitlines` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_سبليك` | `curtsies.formatstring.FmtStr.splice` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_سيتسليك_ويث_طول` | `curtsies.formatstring.FmtStr.setslice_with_length` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_سيتيتيم` | `curtsies.formatstring.FmtStr.setitem` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_فروم_نص` | `curtsies.formatstring.FmtStr.from_str` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_قسّم` | `curtsies.formatstring.FmtStr.split` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_لجوست` | `curtsies.formatstring.FmtStr.ljust` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_ويدث_اوار_سبليتلينيس` | `curtsies.formatstring.FmtStr.width_aware_splitlines` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_ويدث_اوار_شريحة` | `curtsies.formatstring.FmtStr.width_aware_slice` | دالة |
| `كورتسيس_فورماتسترينج_فمت_نص_ويدث_عند_وفسيت` | `curtsies.formatstring.FmtStr.width_at_offset` | دالة |
| `كورتسيس_فورماتسترينج_فمتستر` | `curtsies.formatstring.fmtstr` | دالة |
| `كورتسيس_فورماتسترينج_لينيسبليت` | `curtsies.formatstring.linesplit` | دالة |
| `كورتسيس_فورماتسترينج_مقطع` | `curtsies.formatstring.Chunk` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_ريبر_جزء` | `curtsies.formatstring.Chunk.repr_part` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_سبليتير` | `curtsies.formatstring.Chunk.splitter` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_سبليتير_2` | `curtsies.formatstring.ChunkSplitter` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_سبليتير_ريكويست` | `curtsies.formatstring.ChunkSplitter.request` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_سبليتير_رينيت` | `curtsies.formatstring.ChunkSplitter.reinit` | دالة |
| `كورتسيس_فورماتسترينج_مقطع_كولور_نص` | `curtsies.formatstring.Chunk.color_str` | دالة |
| `كورتسيس_فورماتسترينج_نورماليز_شريحة` | `curtsies.formatstring.normalize_slice` | دالة |
| `كورتسيس_فورماتسترينج_ويدث_اوار_شريحة` | `curtsies.formatstring.width_aware_slice` | دالة |
| `كورتسيس_فورماتسترينج_ينتيرفال_وفيرلاب` | `curtsies.formatstring.interval_overlap` | دالة |
| `كورتسيس_فورماتسترينجاري_FS_اري` | `curtsies.formatstringarray.FSArray` | دالة |
| `كورتسيس_فورماتسترينجاري_FS_اري_دومب_ديسبلي` | `curtsies.formatstringarray.FSArray.dumb_display` | دالة |
| `كورتسيس_فورماتسترينجاري_FS_اري_ديف` | `curtsies.formatstringarray.FSArray.diff` | دالة |
| `كورتسيس_فورماتسترينجاري_اسيرت_FS_اريس_يكوال` | `curtsies.formatstringarray.assertFSArraysEqual` | دالة |
| `كورتسيس_فورماتسترينجاري_اسيرت_FS_اريس_يكوال_يجنورينج_فورماتينج` | `curtsies.formatstringarray.assertFSArraysEqualIgnoringFormatting` | دالة |
| `كورتسيس_فورماتسترينجاري_سليسيسيز` | `curtsies.formatstringarray.slicesize` | دالة |
| `كورتسيس_فورماتسترينجاري_سيمبل_فورمات` | `curtsies.formatstringarray.simple_format` | دالة |
| `كورتسيس_فورماتسترينجاري_فساري` | `curtsies.formatstringarray.fsarray` | دالة |
| `كورتسيس_كونفيجفيل_كيناميس_مفتاح_طبّق` | `curtsies.configfile_keynames.KeyMap` | دالة |
| `كورتسيس_نافذة_أساس_نافذة` | `curtsies.window.BaseWindow` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_اري_فروم_نص` | `curtsies.window.BaseWindow.array_from_text` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_اري_فروم_نص_رك` | `curtsies.window.BaseWindow.array_from_text_rc` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_اكتب` | `curtsies.window.BaseWindow.write` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_جلب_تيرم_هو` | `curtsies.window.BaseWindow.get_term_hw` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_ريندير_إلى_تيرمينال` | `curtsies.window.BaseWindow.render_to_terminal` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_سكرول_دون` | `curtsies.window.BaseWindow.scroll_down` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_عند_تيرمينال_حجم_تشانج` | `curtsies.window.BaseWindow.on_terminal_size_change` | دالة |
| `كورتسيس_نافذة_أساس_نافذة_فمتستر_إلى_ستداوت_كسفورم` | `curtsies.window.BaseWindow.fmtstr_to_stdout_xform` | دالة |
| `كورتسيس_نافذة_ديمو` | `curtsies.window.demo` | دالة |
| `كورتسيس_نافذة_فولسكرين_نافذة` | `curtsies.window.FullscreenWindow` | دالة |
| `كورتسيس_نافذة_فولسكرين_نافذة_ريندير_إلى_تيرمينال` | `curtsies.window.FullscreenWindow.render_to_terminal` | دالة |
| `كورتسيس_نافذة_كورسور_اوار_نافذة` | `curtsies.window.CursorAwareWindow` | دالة |
| `كورتسيس_نافذة_كورسور_اوار_نافذة_جلب_كورسور_بوسيتيون` | `curtsies.window.CursorAwareWindow.get_cursor_position` | دالة |
| `كورتسيس_نافذة_كورسور_اوار_نافذة_جلب_كورسور_فيرتيكال_ديف` | `curtsies.window.CursorAwareWindow.get_cursor_vertical_diff` | دالة |
| `كورتسيس_نافذة_كورسور_اوار_نافذة_ريندير_إلى_تيرمينال` | `curtsies.window.CursorAwareWindow.render_to_terminal` | دالة |
| `كورتسيس_نافذة_مين` | `curtsies.window.main` | دالة |
| `كورتسيس_يسكسيقبارس_احذف_انسي` | `curtsies.escseqparse.remove_ansi` | دالة |
| `كورتسيس_يسكسيقبارس_بارس` | `curtsies.escseqparse.parse` | دالة |
| `كورتسيس_يسكسيقبارس_بيل_وف_يسك_كود` | `curtsies.escseqparse.peel_off_esc_code` | دالة |
| `كورتسيس_يسكسيقبارس_توكين_نوع` | `curtsies.escseqparse.token_type` | دالة |
| `كورتسيس_يفينتس_ب_يفينت` | `curtsies.events.pp_event` | دالة |
| `كورتسيس_يفينتس_باست_يفينت` | `curtsies.events.PasteEvent` | دالة |
| `كورتسيس_يفينتس_تري_مفاتيح` | `curtsies.events.try_keys` | دالة |
| `كورتسيس_يفينتس_جلب_مفتاح` | `curtsies.events.get_key` | دالة |
| `كورتسيس_يفينتس_ديكودابل` | `curtsies.events.decodable` | دالة |
| `كورتسيس_يفينتس_ستشيدوليد_يفينت` | `curtsies.events.ScheduledEvent` | دالة |
| `كورتسيس_يفينتس_سيج_صحيح_يفينت` | `curtsies.events.SigIntEvent` | دالة |
| `كورتسيس_يفينتس_كاولد_بي_ونفينيشيد_حرف` | `curtsies.events.could_be_unfinished_char` | دالة |
| `كورتسيس_يفينتس_كاولد_بي_ونفينيشيد_وتف_8` | `curtsies.events.could_be_unfinished_utf8` | دالة |
| `كورتسيس_يفينتس_كورتسيس_اسم` | `curtsies.events.curtsies_name` | دالة |
| `كورتسيس_يفينتس_كيناميس` | `curtsies.events.Keynames` | دالة |
| `كورتسيس_يفينتس_نافذة_تشانج_يفينت` | `curtsies.events.WindowChangeEvent` | دالة |
| `كورتسيس_يفينتس_يفينت` | `curtsies.events.Event` | دالة |
| `كورتسيس_ينبوت_جيتبريفيريدينكودينج` | `curtsies.input.getpreferredencoding` | دالة |
| `كورتسيس_ينبوت_ريبلاسيد_سيج_صحيح_هاندلير` | `curtsies.input.ReplacedSigIntHandler` | دالة |
| `كورتسيس_ينبوت_مين` | `curtsies.input.main` | دالة |
| `كورتسيس_ينبوت_هل_مين_ثريد` | `curtsies.input.is_main_thread` | دالة |
| `كورتسيس_ينبوت_ينبوت` | `curtsies.input.Input` | دالة |
| `كورتسيس_ينبوت_ينبوت_ثريدساف_يفينت_تريجير` | `curtsies.input.Input.threadsafe_event_trigger` | دالة |
| `كورتسيس_ينبوت_ينبوت_ستشيدوليد_يفينت_تريجير` | `curtsies.input.Input.scheduled_event_trigger` | دالة |
| `كورتسيس_ينبوت_ينبوت_سيجينت_هاندلير` | `curtsies.input.Input.sigint_handler` | دالة |
| `كورتسيس_ينبوت_ينبوت_سيند` | `curtsies.input.Input.send` | دالة |
| `كورتسيس_ينبوت_ينبوت_فيلينو` | `curtsies.input.Input.fileno` | دالة |
| `كورتسيس_ينبوت_ينبوت_ونجيت_بايتات` | `curtsies.input.Input.unget_bytes` | دالة |
| `كورتسيس_ينبوت_ينبوت_يفينت_تريجير` | `curtsies.input.Input.event_trigger` | دالة |
| `كورتسيس_تيرمفورماتكونستانتس_RESET_ALL` | `curtsies.termformatconstants.RESET_ALL` | ثابت |
| `كورتسيس_تيرمفورماتكونستانتس_RESET_BG` | `curtsies.termformatconstants.RESET_BG` | ثابت |
| `كورتسيس_تيرمفورماتكونستانتس_RESET_FG` | `curtsies.termformatconstants.RESET_FG` | ثابت |
| `كورتسيس_فورماتسترينج_RESET_ALL` | `curtsies.formatstring.RESET_ALL` | ثابت |
| `كورتسيس_فورماتسترينج_RESET_BG` | `curtsies.formatstring.RESET_BG` | ثابت |
| `كورتسيس_فورماتسترينج_RESET_FG` | `curtsies.formatstring.RESET_FG` | ثابت |
| `كورتسيس_يسكسيقبارس_RESET_ALL` | `curtsies.escseqparse.RESET_ALL` | ثابت |
| `كورتسيس_يسكسيقبارس_RESET_BG` | `curtsies.escseqparse.RESET_BG` | ثابت |
| `كورتسيس_يسكسيقبارس_RESET_FG` | `curtsies.escseqparse.RESET_FG` | ثابت |
| `كورتسيس_يفينتس_MAX_كيبريس_SIZE` | `curtsies.events.MAX_KEYPRESS_SIZE` | ثابت |
| `كورتسيس_ينبوت_READ_SIZE` | `curtsies.input.READ_SIZE` | ثابت |
