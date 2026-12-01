"""مولّد تلقائياً — مكتبة png لـ APL.

صور PNG.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية png، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PNG_FUNCS = {
    "بي_ان_جي_ادام_7_جينيرات": "png.adam7_generate",
    "بي_ان_جي_افتراضي": "png.Default",
    "بي_ان_جي_اكتب_تشونكس": "png.write_chunks",
    "بي_ان_جي_اكتب_مقطع": "png.write_chunk",
    "بي_ان_جي_باك_روس": "png.pack_rows",
    "بي_ان_جي_بروتوكول_خطأ": "png.ProtocolError",
    "بي_ان_جي_بيناري_ستداوت": "png.binary_stdout",
    "بي_ان_جي_بيناري_ستدين": "png.binary_stdin",
    "بي_ان_جي_تشيك_باليت": "png.check_palette",
    "بي_ان_جي_تشيك_بيتديبث_ريسكال": "png.check_bitdepth_rescale",
    "بي_ان_جي_تشيك_بيتديبث_كولورتيب": "png.check_bitdepth_colortype",
    "بي_ان_جي_تشيك_سيزيس": "png.check_sizes",
    "بي_ان_جي_تشيك_كولور": "png.check_color",
    "بي_ان_جي_جمّع": "png.group",
    "بي_ان_جي_خطأ": "png.Error",
    "بي_ان_جي_ديكومبريس": "png.decompress",
    "بي_ان_جي_ريدير": "png.Reader",
    "بي_ان_جي_ريدير_اس_RGB": "png.Reader.asRGB",
    "بي_ان_جي_ريدير_اس_RGBA": "png.Reader.asRGBA",
    "بي_ان_جي_ريدير_اس_RGBA_8": "png.Reader.asRGBA8",
    "بي_ان_جي_ريدير_اس_RGB_8": "png.Reader.asRGB8",
    "بي_ان_جي_ريدير_اس_ديريكت": "png.Reader.asDirect",
    "بي_ان_جي_ريدير_اقرأ": "png.Reader.read",
    "بي_ان_جي_ريدير_اقرأ_فلات": "png.Reader.read_flat",
    "بي_ان_جي_ريدير_باليت": "png.Reader.palette",
    "بي_ان_جي_ريدير_بروسيس_مقطع": "png.Reader.process_chunk",
    "بي_ان_جي_ريدير_بريمبل": "png.Reader.preamble",
    "بي_ان_جي_ريدير_تشونكس": "png.Reader.chunks",
    "بي_ان_جي_ريدير_فاليدات_سيجناتور": "png.Reader.validate_signature",
    "بي_ان_جي_ريدير_مقطع": "png.Reader.chunk",
    "بي_ان_جي_ريدير_وندو_صفّي": "png.Reader.undo_filter",
    "بي_ان_جي_ريسكال_روس": "png.rescale_rows",
    "بي_ان_جي_فروم_اري": "png.from_array",
    "بي_ان_جي_فورمات_خطأ": "png.FormatError",
    "بي_ان_جي_كلي_افتح": "png.cli_open",
    "بي_ان_جي_كونفيرت_رجب_إلى_رجبا": "png.convert_rgb_to_rgba",
    "بي_ان_جي_كونفيرت_ل_إلى_رجبا": "png.convert_l_to_rgba",
    "بي_ان_جي_كونفيرت_لا_إلى_رجبا": "png.convert_la_to_rgba",
    "بي_ان_جي_ماك_باليت_تشونكس": "png.make_palette_chunks",
    "بي_ان_جي_مقطع_خطأ": "png.ChunkError",
    "بي_ان_جي_مين": "png.main",
    "بي_ان_جي_هل_طبيعي": "png.is_natural",
    "بي_ان_جي_وريتير": "png.Writer",
    "بي_ان_جي_وريتير_اري_سكانلينيس": "png.Writer.array_scanlines",
    "بي_ان_جي_وريتير_اري_سكانلينيس_ينتيرلاك": "png.Writer.array_scanlines_interlace",
    "بي_ان_جي_وريتير_اكتب": "png.Writer.write",
    "بي_ان_جي_وريتير_اكتب_اري": "png.Writer.write_array",
    "بي_ان_جي_وريتير_اكتب_باسيس": "png.Writer.write_passes",
    "بي_ان_جي_وريتير_اكتب_باكيد": "png.Writer.write_packed",
    "بي_ان_جي_وريتير_اكتب_بريمبل": "png.Writer.write_preamble",
    "بي_ان_جي_ونباك_روس": "png.unpack_rows",
    "بي_ان_جي_وندو_صفّي_بايث": "png.undo_filter_paeth",
    "بي_ان_جي_وندو_صفّي_سوب": "png.undo_filter_sub",
    "بي_ان_جي_وندو_صفّي_متوسط": "png.undo_filter_average",
    "بي_ان_جي_وندو_صفّي_وب": "png.undo_filter_up",
    "بي_ان_جي_يساري": "png.isarray",
    "بي_ان_جي_يماج": "png.Image",
    "بي_ان_جي_يماج_اكتب": "png.Image.write",
    "بي_ان_جي_يماج_تدفق": "png.Image.stream",
    "بي_ان_جي_يماج_ساف": "png.Image.save",
}

PNG_CONSTS = {
}

IMPORT_MODULES = ['png']
IMPORT_CHECK = r"(?<![\w.])(?:png)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PNG_HELP = [
    "# png - صور PNG",
]

_PNG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _png_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PNG_CONSTS:
        return PNG_CONSTS[word]
    if word in PNG_FUNCS:
        return PNG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PNG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PNG_TOKEN.sub(_png_replace, text)
