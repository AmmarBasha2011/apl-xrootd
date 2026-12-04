"""مولّد تلقائياً — مكتبة xrootd لـ APL.

مكتبة XRootD للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية XRootD، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XROOTD_FUNCS = {
    "X_روت_D_كلينت_أعلام_ينوم": "XRootD.client.flags.enum",
    "X_روت_D_كلينت_تاب_تاب_كلينت": "XRootD.client.tape.TapeClient",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ارتشيف_معلومات": "XRootD.client.tape.TapeClient.archive_info",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ديسكوفير": "XRootD.client.tape.TapeClient.discover",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ريليس": "XRootD.client.tape.TapeClient.release",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ستاج": "XRootD.client.tape.TapeClient.stage",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_احذف": "XRootD.client.tape.TapeClient.stage_delete",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_ستاتوس": "XRootD.client.tape.TapeClient.stage_status",
    "X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_كانسيل": "XRootD.client.tape.TapeClient.stage_cancel",
    "X_روت_D_كلينت_جلوب_فونكس_جلوب": "XRootD.client.glob_funcs.glob",
    "X_روت_D_كلينت_جلوب_فونكس_قسّم_ورل": "XRootD.client.glob_funcs.split_url",
    "X_روت_D_كلينت_جلوب_فونكس_كسروتد_يجلوب": "XRootD.client.glob_funcs.xrootd_iglob",
    "X_روت_D_كلينت_جلوب_فونكس_يجلوب": "XRootD.client.glob_funcs.iglob",
    "X_روت_D_كلينت_جلوب_فونكس_يكستراكت_ورل_بارامس": "XRootD.client.glob_funcs.extract_url_params",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_اوثوريزاتيون_خطأ": "XRootD.client.responses.XRootDAuthorizationError",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_تشيكسوم_خطأ": "XRootD.client.responses.XRootDChecksumError",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_خطأ": "XRootD.client.responses.XRootDError",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس": "XRootD.client.responses.XRootDStatus",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس_استثناء": "XRootD.client.responses.XRootDStatus.exception",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس_ريس_عند_خطأ": "XRootD.client.responses.XRootDStatus.raise_on_error",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_مهلة_خطأ": "XRootD.client.responses.XRootDTimeoutError",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_نوت_فاوند_خطأ": "XRootD.client.responses.XRootDNotFoundError",
    "X_روت_D_كلينت_ريسبونسيس_X_روت_D_وبيراتيون_خطأ": "XRootD.client.responses.XRootDOperationError",
    "X_روت_D_كلينت_ريسبونسيس_بروتوكول_معلومات": "XRootD.client.responses.ProtocolInfo",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ارتشيف_معلومات": "XRootD.client.responses.TapeArchiveInfo",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ريسبونس": "XRootD.client.responses.TapeStageResponse",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس": "XRootD.client.responses.TapeStageStatus",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس_ملف_ستاتوس": "XRootD.client.responses.TapeStageStatus.file_status",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس_هل_عند_ديسك": "XRootD.client.responses.TapeStageStatus.is_on_disk",
    "X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ملف_ستاتوس": "XRootD.client.responses.TapeStageFileStatus",
    "X_روت_D_كلينت_ريسبونسيس_تاب_يندبوينت": "XRootD.client.responses.TapeEndpoint",
    "X_روت_D_كلينت_ريسبونسيس_حالة_معلومات": "XRootD.client.responses.StatInfo",
    "X_روت_D_كلينت_ريسبونسيس_حالة_معلومات_VFS": "XRootD.client.responses.StatInfoVFS",
    "X_روت_D_كلينت_ريسبونسيس_ديريكتوري_قائمة": "XRootD.client.responses.DirectoryList",
    "X_روت_D_كلينت_ريسبونسيس_ريس_عند_خطأ": "XRootD.client.responses.raise_on_error",
    "X_روت_D_كلينت_ريسبونسيس_ستروكت": "XRootD.client.responses.Struct",
    "X_روت_D_كلينت_ريسبونسيس_فيكتور_اقرأ_معلومات": "XRootD.client.responses.VectorReadInfo",
    "X_روت_D_كلينت_ريسبونسيس_قائمة_ينتري": "XRootD.client.responses.ListEntry",
    "X_روت_D_كلينت_ريسبونسيس_لوكاتيون": "XRootD.client.responses.Location",
    "X_روت_D_كلينت_ريسبونسيس_لوكاتيون_معلومات": "XRootD.client.responses.LocationInfo",
    "X_روت_D_كلينت_ريسبونسيس_مقطع_معلومات": "XRootD.client.responses.ChunkInfo",
    "X_روت_D_كلينت_ريسبونسيس_هوست_قائمة": "XRootD.client.responses.HostList",
    "X_روت_D_كلينت_ريسبونسيس_هوست_معلومات": "XRootD.client.responses.HostInfo",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم": "XRootD.client.filesystem.FileSystem",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_انسخ": "XRootD.client.filesystem.FileSystem.copy",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بروتوكول": "XRootD.client.filesystem.FileSystem.protocol",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بريبار": "XRootD.client.filesystem.FileSystem.prepare",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بينج": "XRootD.client.filesystem.FileSystem.ping",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ترونكات": "XRootD.client.filesystem.FileSystem.truncate",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_تشمود": "XRootD.client.filesystem.FileSystem.chmod",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_جلب_بروبيرتي": "XRootD.client.filesystem.FileSystem.get_property",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_جلب_كساتر": "XRootD.client.filesystem.FileSystem.get_xattr",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_حالة": "XRootD.client.filesystem.FileSystem.stat",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديبلوكات": "XRootD.client.filesystem.FileSystem.deeplocate",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديرليست": "XRootD.client.filesystem.FileSystem.dirlist",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديل_كساتر": "XRootD.client.filesystem.FileSystem.del_xattr",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_رم": "XRootD.client.filesystem.FileSystem.rm",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_رمدير": "XRootD.client.filesystem.FileSystem.rmdir",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ستاتفس": "XRootD.client.filesystem.FileSystem.statvfs",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_سيندينفو": "XRootD.client.filesystem.FileSystem.sendinfo",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ضبط_بروبيرتي": "XRootD.client.filesystem.FileSystem.set_property",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ضبط_كساتر": "XRootD.client.filesystem.FileSystem.set_xattr",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_قائمة_كساتر": "XRootD.client.filesystem.FileSystem.list_xattr",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_كات": "XRootD.client.filesystem.FileSystem.cat",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_كويري": "XRootD.client.filesystem.FileSystem.query",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_لوكات": "XRootD.client.filesystem.FileSystem.locate",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_مف": "XRootD.client.filesystem.FileSystem.mv",
    "X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_مكدير": "XRootD.client.filesystem.FileSystem.mkdir",
    "X_روت_D_كلينت_فيناليز_فيناليز": "XRootD.client.finalize.finalize",
    "X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس": "XRootD.client.copyprocess.CopyProcess",
    "X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_أضف_جوب": "XRootD.client.copyprocess.CopyProcess.add_job",
    "X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_باراليل": "XRootD.client.copyprocess.CopyProcess.parallel",
    "X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_بريبار": "XRootD.client.copyprocess.CopyProcess.prepare",
    "X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_شغّل": "XRootD.client.copyprocess.CopyProcess.run",
    "X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف": "XRootD.client.copyprocess.ProgressHandlerWrapper",
    "X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_بداية": "XRootD.client.copyprocess.ProgressHandlerWrapper.begin",
    "X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_حدّث": "XRootD.client.copyprocess.ProgressHandlerWrapper.update",
    "X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_شاولد_كانسيل": "XRootD.client.copyprocess.ProgressHandlerWrapper.should_cancel",
    "X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_نهاية": "XRootD.client.copyprocess.ProgressHandlerWrapper.end",
    "X_روت_D_كلينت_ملف_ملف": "XRootD.client.file.File",
    "X_روت_D_كلينت_ملف_ملف_أغلق": "XRootD.client.file.File.close",
    "X_روت_D_كلينت_ملف_ملف_افتح": "XRootD.client.file.File.open",
    "X_روت_D_كلينت_ملف_ملف_اقرأ": "XRootD.client.file.File.read",
    "X_روت_D_كلينت_ملف_ملف_اكتب": "XRootD.client.file.File.write",
    "X_روت_D_كلينت_ملف_ملف_التالي": "XRootD.client.file.File.next",
    "X_روت_D_كلينت_ملف_ملف_ترونكات": "XRootD.client.file.File.truncate",
    "X_روت_D_كلينت_ملف_ملف_تزامن": "XRootD.client.file.File.sync",
    "X_روت_D_كلينت_ملف_ملف_جلب_بروبيرتي": "XRootD.client.file.File.get_property",
    "X_روت_D_كلينت_ملف_ملف_جلب_كساتر": "XRootD.client.file.File.get_xattr",
    "X_روت_D_كلينت_ملف_ملف_حالة": "XRootD.client.file.File.stat",
    "X_روت_D_كلينت_ملف_ملف_ديل_كساتر": "XRootD.client.file.File.del_xattr",
    "X_روت_D_كلينت_ملف_ملف_ريدتشونكس": "XRootD.client.file.File.readchunks",
    "X_روت_D_كلينت_ملف_ملف_ريدلين": "XRootD.client.file.File.readline",
    "X_روت_D_كلينت_ملف_ملف_ريدلينيس": "XRootD.client.file.File.readlines",
    "X_روت_D_كلينت_ملف_ملف_ضبط_بروبيرتي": "XRootD.client.file.File.set_property",
    "X_روت_D_كلينت_ملف_ملف_ضبط_كساتر": "XRootD.client.file.File.set_xattr",
    "X_روت_D_كلينت_ملف_ملف_فكنتل": "XRootD.client.file.File.fcntl",
    "X_روت_D_كلينت_ملف_ملف_فيسا": "XRootD.client.file.File.visa",
    "X_روت_D_كلينت_ملف_ملف_فيكتور_اقرأ": "XRootD.client.file.File.vector_read",
    "X_روت_D_كلينت_ملف_ملف_قائمة_كساتر": "XRootD.client.file.File.list_xattr",
    "X_روت_D_كلينت_ملف_ملف_كلون": "XRootD.client.file.File.clone",
    "X_روت_D_كلينت_ملف_ملف_هل_افتح": "XRootD.client.file.File.is_open",
    "X_روت_D_كلينت_ملف_ملف_وبينوسينجتيمبلات": "XRootD.client.file.File.openusingtemplate",
    "X_روت_D_كلينت_وتيلس_اسينك_ريسبونس_هاندلير": "XRootD.client.utils.AsyncResponseHandler",
    "X_روت_D_كلينت_وتيلس_اسينك_ريسبونس_هاندلير_انتظار": "XRootD.client.utils.AsyncResponseHandler.wait",
    "X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير": "XRootD.client.utils.CopyProgressHandler",
    "X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_بداية": "XRootD.client.utils.CopyProgressHandler.begin",
    "X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_حدّث": "XRootD.client.utils.CopyProgressHandler.update",
    "X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_شاولد_كانسيل": "XRootD.client.utils.CopyProgressHandler.should_cancel",
    "X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_نهاية": "XRootD.client.utils.CopyProgressHandler.end",
    "X_روت_D_كلينت_وتيلس_رد_نداء_غلاف": "XRootD.client.utils.CallbackWrapper",
    "X_روت_D_كلينت_ورل_URL": "XRootD.client.url.URL",
    "X_روت_D_كلينت_ورل_URL_امسح": "XRootD.client.url.URL.clear",
    "X_روت_D_كلينت_ورل_URL_هل_فاليد": "XRootD.client.url.URL.is_valid",
    "X_روت_D_كلينت_ينف_ضبط_سجل_ليفيل": "XRootD.client.env.SetLogLevel",
    "X_روت_D_كلينت_ينف_ضبط_سجل_ماسك": "XRootD.client.env.SetLogMask",
    "X_روت_D_كلينت_ينف_ينف_بوت_صحيح": "XRootD.client.env.EnvPutInt",
    "X_روت_D_كلينت_ينف_ينف_بوت_نص": "XRootD.client.env.EnvPutString",
    "X_روت_D_كلينت_ينف_ينف_جلب_افتراضي": "XRootD.client.env.EnvGetDefault",
    "X_روت_D_كلينت_ينف_ينف_جلب_صحيح": "XRootD.client.env.EnvGetInt",
    "X_روت_D_كلينت_ينف_ينف_جلب_نص": "XRootD.client.env.EnvGetString",
    "X_روت_D_كلينت_ينف_ينف_ديل_صحيح": "XRootD.client.env.EnvDelInt",
    "X_روت_D_كلينت_ينف_ينف_ديل_نص": "XRootD.client.env.EnvDelString",
}

XROOTD_CONSTS = {
}

IMPORT_MODULES = ['XRootD', 'XRootD.client.copyprocess', 'XRootD.client.env', 'XRootD.client.file', 'XRootD.client.filesystem', 'XRootD.client.finalize', 'XRootD.client.flags', 'XRootD.client.glob_funcs', 'XRootD.client.responses', 'XRootD.client.tape', 'XRootD.client.url', 'XRootD.client.utils']
IMPORT_CHECK = r"(?<![\w.])(?:XRootD)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XROOTD_HELP = [
    "# xrootd - مكتبة XRootD للغة APL",
]

_XROOTD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xrootd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XROOTD_CONSTS:
        return XROOTD_CONSTS[word]
    if word in XROOTD_FUNCS:
        return XROOTD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XROOTD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XROOTD_TOKEN.sub(_xrootd_replace, text)
