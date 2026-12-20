# Royal Chess — بناء تطبيق الأندرويد على GitHub

الملفات اللي ترفعها (كلها ملفات عادية، مفيش فولدرات غير .github):
- www.zip  (اللعبة، ما تفكوش)
- pieces.zip  (اختياري: ملفاتك الـ12 صور القطع wK.svg ... bP.svg داخل zip واحد)
- puzzles.json  (اختياري)
- package.json و capacitor.config.json و .gitignore
- .github/workflows/android.yml  (اعمله بـ Add file > Create new file، واكتب الاسم بالمسار كامل)

بعد الرفع: تبويب Actions > Build Android APK > نزّل royal-chess-apk من Artifacts وثبّت app-debug.apk
