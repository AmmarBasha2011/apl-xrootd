Last updated: 2026-12-04

# مكتبة xrootd للغة APL

مكتبة XRootD للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `XRootD`.

## التثبيت

```
عمار مكتبة تحميل xrootd
```

أو من داخل مشروعك:

```apl
استورد XRootD
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `XRootD`، فلازم تكون متسطبة:

```
pip install xrootd
```

## الكلمات اللي بتضيفها

**123 عنصراً عربياً** (الدوال: 123، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `X_روت_D_كلينت_أعلام_ينوم` | `XRootD.client.flags.enum` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت` | `XRootD.client.tape.TapeClient` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ارتشيف_معلومات` | `XRootD.client.tape.TapeClient.archive_info` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ديسكوفير` | `XRootD.client.tape.TapeClient.discover` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ريليس` | `XRootD.client.tape.TapeClient.release` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ستاج` | `XRootD.client.tape.TapeClient.stage` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_احذف` | `XRootD.client.tape.TapeClient.stage_delete` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_ستاتوس` | `XRootD.client.tape.TapeClient.stage_status` | دالة |
| `X_روت_D_كلينت_تاب_تاب_كلينت_ستاج_كانسيل` | `XRootD.client.tape.TapeClient.stage_cancel` | دالة |
| `X_روت_D_كلينت_جلوب_فونكس_جلوب` | `XRootD.client.glob_funcs.glob` | دالة |
| `X_روت_D_كلينت_جلوب_فونكس_قسّم_ورل` | `XRootD.client.glob_funcs.split_url` | دالة |
| `X_روت_D_كلينت_جلوب_فونكس_كسروتد_يجلوب` | `XRootD.client.glob_funcs.xrootd_iglob` | دالة |
| `X_روت_D_كلينت_جلوب_فونكس_يجلوب` | `XRootD.client.glob_funcs.iglob` | دالة |
| `X_روت_D_كلينت_جلوب_فونكس_يكستراكت_ورل_بارامس` | `XRootD.client.glob_funcs.extract_url_params` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_اوثوريزاتيون_خطأ` | `XRootD.client.responses.XRootDAuthorizationError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_تشيكسوم_خطأ` | `XRootD.client.responses.XRootDChecksumError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_خطأ` | `XRootD.client.responses.XRootDError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس` | `XRootD.client.responses.XRootDStatus` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس_استثناء` | `XRootD.client.responses.XRootDStatus.exception` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_ستاتوس_ريس_عند_خطأ` | `XRootD.client.responses.XRootDStatus.raise_on_error` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_مهلة_خطأ` | `XRootD.client.responses.XRootDTimeoutError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_نوت_فاوند_خطأ` | `XRootD.client.responses.XRootDNotFoundError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_X_روت_D_وبيراتيون_خطأ` | `XRootD.client.responses.XRootDOperationError` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_بروتوكول_معلومات` | `XRootD.client.responses.ProtocolInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ارتشيف_معلومات` | `XRootD.client.responses.TapeArchiveInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ريسبونس` | `XRootD.client.responses.TapeStageResponse` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس` | `XRootD.client.responses.TapeStageStatus` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس_ملف_ستاتوس` | `XRootD.client.responses.TapeStageStatus.file_status` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ستاتوس_هل_عند_ديسك` | `XRootD.client.responses.TapeStageStatus.is_on_disk` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_ستاج_ملف_ستاتوس` | `XRootD.client.responses.TapeStageFileStatus` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_تاب_يندبوينت` | `XRootD.client.responses.TapeEndpoint` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_حالة_معلومات` | `XRootD.client.responses.StatInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_حالة_معلومات_VFS` | `XRootD.client.responses.StatInfoVFS` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_ديريكتوري_قائمة` | `XRootD.client.responses.DirectoryList` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_ريس_عند_خطأ` | `XRootD.client.responses.raise_on_error` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_ستروكت` | `XRootD.client.responses.Struct` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_فيكتور_اقرأ_معلومات` | `XRootD.client.responses.VectorReadInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_قائمة_ينتري` | `XRootD.client.responses.ListEntry` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_لوكاتيون` | `XRootD.client.responses.Location` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_لوكاتيون_معلومات` | `XRootD.client.responses.LocationInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_مقطع_معلومات` | `XRootD.client.responses.ChunkInfo` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_هوست_قائمة` | `XRootD.client.responses.HostList` | دالة |
| `X_روت_D_كلينت_ريسبونسيس_هوست_معلومات` | `XRootD.client.responses.HostInfo` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم` | `XRootD.client.filesystem.FileSystem` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_انسخ` | `XRootD.client.filesystem.FileSystem.copy` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بروتوكول` | `XRootD.client.filesystem.FileSystem.protocol` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بريبار` | `XRootD.client.filesystem.FileSystem.prepare` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_بينج` | `XRootD.client.filesystem.FileSystem.ping` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ترونكات` | `XRootD.client.filesystem.FileSystem.truncate` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_تشمود` | `XRootD.client.filesystem.FileSystem.chmod` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_جلب_بروبيرتي` | `XRootD.client.filesystem.FileSystem.get_property` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_جلب_كساتر` | `XRootD.client.filesystem.FileSystem.get_xattr` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_حالة` | `XRootD.client.filesystem.FileSystem.stat` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديبلوكات` | `XRootD.client.filesystem.FileSystem.deeplocate` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديرليست` | `XRootD.client.filesystem.FileSystem.dirlist` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ديل_كساتر` | `XRootD.client.filesystem.FileSystem.del_xattr` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_رم` | `XRootD.client.filesystem.FileSystem.rm` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_رمدير` | `XRootD.client.filesystem.FileSystem.rmdir` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ستاتفس` | `XRootD.client.filesystem.FileSystem.statvfs` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_سيندينفو` | `XRootD.client.filesystem.FileSystem.sendinfo` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ضبط_بروبيرتي` | `XRootD.client.filesystem.FileSystem.set_property` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_ضبط_كساتر` | `XRootD.client.filesystem.FileSystem.set_xattr` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_قائمة_كساتر` | `XRootD.client.filesystem.FileSystem.list_xattr` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_كات` | `XRootD.client.filesystem.FileSystem.cat` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_كويري` | `XRootD.client.filesystem.FileSystem.query` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_لوكات` | `XRootD.client.filesystem.FileSystem.locate` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_مف` | `XRootD.client.filesystem.FileSystem.mv` | دالة |
| `X_روت_D_كلينت_فيليسيستيم_ملف_سيستيم_مكدير` | `XRootD.client.filesystem.FileSystem.mkdir` | دالة |
| `X_روت_D_كلينت_فيناليز_فيناليز` | `XRootD.client.finalize.finalize` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس` | `XRootD.client.copyprocess.CopyProcess` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_أضف_جوب` | `XRootD.client.copyprocess.CopyProcess.add_job` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_باراليل` | `XRootD.client.copyprocess.CopyProcess.parallel` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_بريبار` | `XRootD.client.copyprocess.CopyProcess.prepare` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_انسخ_بروسيس_شغّل` | `XRootD.client.copyprocess.CopyProcess.run` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف` | `XRootD.client.copyprocess.ProgressHandlerWrapper` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_بداية` | `XRootD.client.copyprocess.ProgressHandlerWrapper.begin` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_حدّث` | `XRootD.client.copyprocess.ProgressHandlerWrapper.update` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_شاولد_كانسيل` | `XRootD.client.copyprocess.ProgressHandlerWrapper.should_cancel` | دالة |
| `X_روت_D_كلينت_كوبيبروسيس_بروجريس_هاندلير_غلاف_نهاية` | `XRootD.client.copyprocess.ProgressHandlerWrapper.end` | دالة |
| `X_روت_D_كلينت_ملف_ملف` | `XRootD.client.file.File` | دالة |
| `X_روت_D_كلينت_ملف_ملف_أغلق` | `XRootD.client.file.File.close` | دالة |
| `X_روت_D_كلينت_ملف_ملف_افتح` | `XRootD.client.file.File.open` | دالة |
| `X_روت_D_كلينت_ملف_ملف_اقرأ` | `XRootD.client.file.File.read` | دالة |
| `X_روت_D_كلينت_ملف_ملف_اكتب` | `XRootD.client.file.File.write` | دالة |
| `X_روت_D_كلينت_ملف_ملف_التالي` | `XRootD.client.file.File.next` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ترونكات` | `XRootD.client.file.File.truncate` | دالة |
| `X_روت_D_كلينت_ملف_ملف_تزامن` | `XRootD.client.file.File.sync` | دالة |
| `X_روت_D_كلينت_ملف_ملف_جلب_بروبيرتي` | `XRootD.client.file.File.get_property` | دالة |
| `X_روت_D_كلينت_ملف_ملف_جلب_كساتر` | `XRootD.client.file.File.get_xattr` | دالة |
| `X_روت_D_كلينت_ملف_ملف_حالة` | `XRootD.client.file.File.stat` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ديل_كساتر` | `XRootD.client.file.File.del_xattr` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ريدتشونكس` | `XRootD.client.file.File.readchunks` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ريدلين` | `XRootD.client.file.File.readline` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ريدلينيس` | `XRootD.client.file.File.readlines` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ضبط_بروبيرتي` | `XRootD.client.file.File.set_property` | دالة |
| `X_روت_D_كلينت_ملف_ملف_ضبط_كساتر` | `XRootD.client.file.File.set_xattr` | دالة |
| `X_روت_D_كلينت_ملف_ملف_فكنتل` | `XRootD.client.file.File.fcntl` | دالة |
| `X_روت_D_كلينت_ملف_ملف_فيسا` | `XRootD.client.file.File.visa` | دالة |
| `X_روت_D_كلينت_ملف_ملف_فيكتور_اقرأ` | `XRootD.client.file.File.vector_read` | دالة |
| `X_روت_D_كلينت_ملف_ملف_قائمة_كساتر` | `XRootD.client.file.File.list_xattr` | دالة |
| `X_روت_D_كلينت_ملف_ملف_كلون` | `XRootD.client.file.File.clone` | دالة |
| `X_روت_D_كلينت_ملف_ملف_هل_افتح` | `XRootD.client.file.File.is_open` | دالة |
| `X_روت_D_كلينت_ملف_ملف_وبينوسينجتيمبلات` | `XRootD.client.file.File.openusingtemplate` | دالة |
| `X_روت_D_كلينت_وتيلس_اسينك_ريسبونس_هاندلير` | `XRootD.client.utils.AsyncResponseHandler` | دالة |
| `X_روت_D_كلينت_وتيلس_اسينك_ريسبونس_هاندلير_انتظار` | `XRootD.client.utils.AsyncResponseHandler.wait` | دالة |
| `X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير` | `XRootD.client.utils.CopyProgressHandler` | دالة |
| `X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_بداية` | `XRootD.client.utils.CopyProgressHandler.begin` | دالة |
| `X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_حدّث` | `XRootD.client.utils.CopyProgressHandler.update` | دالة |
| `X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_شاولد_كانسيل` | `XRootD.client.utils.CopyProgressHandler.should_cancel` | دالة |
| `X_روت_D_كلينت_وتيلس_انسخ_بروجريس_هاندلير_نهاية` | `XRootD.client.utils.CopyProgressHandler.end` | دالة |
| `X_روت_D_كلينت_وتيلس_رد_نداء_غلاف` | `XRootD.client.utils.CallbackWrapper` | دالة |
| `X_روت_D_كلينت_ورل_URL` | `XRootD.client.url.URL` | دالة |
| `X_روت_D_كلينت_ورل_URL_امسح` | `XRootD.client.url.URL.clear` | دالة |
| `X_روت_D_كلينت_ورل_URL_هل_فاليد` | `XRootD.client.url.URL.is_valid` | دالة |
| `X_روت_D_كلينت_ينف_ضبط_سجل_ليفيل` | `XRootD.client.env.SetLogLevel` | دالة |
| `X_روت_D_كلينت_ينف_ضبط_سجل_ماسك` | `XRootD.client.env.SetLogMask` | دالة |
| `X_روت_D_كلينت_ينف_ينف_بوت_صحيح` | `XRootD.client.env.EnvPutInt` | دالة |
| `X_روت_D_كلينت_ينف_ينف_بوت_نص` | `XRootD.client.env.EnvPutString` | دالة |
| `X_روت_D_كلينت_ينف_ينف_جلب_افتراضي` | `XRootD.client.env.EnvGetDefault` | دالة |
| `X_روت_D_كلينت_ينف_ينف_جلب_صحيح` | `XRootD.client.env.EnvGetInt` | دالة |
| `X_روت_D_كلينت_ينف_ينف_جلب_نص` | `XRootD.client.env.EnvGetString` | دالة |
| `X_روت_D_كلينت_ينف_ينف_ديل_صحيح` | `XRootD.client.env.EnvDelInt` | دالة |
| `X_روت_D_كلينت_ينف_ينف_ديل_نص` | `XRootD.client.env.EnvDelString` | دالة |
