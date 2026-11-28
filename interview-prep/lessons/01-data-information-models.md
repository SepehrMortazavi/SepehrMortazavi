# درس ۱: داده، اطلاعات، مدل اطلاعاتی و مدل داده

## ۱. داده (Data) و اطلاعات (Information)

- **تعریف رسمی داده** طبق استاندارد (ISO/IEC 2382):
  > reinterpretable representation of information in a formalized manner suitable for communication, interpretation, or processing

  یعنی داده شکل ثبت‌شده و قاعده‌مند چیزی است که می‌شود ذخیره کرد، فرستاد و تفسیر کرد.
- **اطلاعات** داده‌ای است که زمینه و معنا پیدا کرده. مثال: عدد ۴۲ به‌تنهایی داده است، ولی «۴۲ دیسک ترمز آماده‌ی ارسال در انبار A، ساعت ۸» اطلاعات است.
- **هرم (DIKW)**، از پایین به بالا: داده (Data)، اطلاعات (Information)، دانش (Knowledge)، خرد (Wisdom).
- **مسئله‌ی اصلی در تبادل داده:** گیرنده فقط همان چیزی را دارد که دریافت کرده. پس یا معنا باید همراه داده برود (پیام خودتوصیف)، یا دو طرف باید از قبل روی معنا توافق کرده باشند. آن توافق قبلی همان مدل اطلاعاتی مشترک است.

## ۲. مدل اطلاعاتی (Information Model / Informationsmodell)

- طبق (RFC 3444)، مدل اطلاعاتی در **سطح مفهومی** است. موجودیت‌ها، ویژگی‌ها، روابط و معنای آن‌ها را **مستقل از فناوری و پروتکل** توصیف می‌کند.
- معمولاً با (UML Class Diagram) رسم می‌شود.
- معمولاً از روی استانداردهای موجود ساخته می‌شود:

| حوزه | استاندارد |
|---|---|
| تجارت و سفارش | (UBL) |
| سلامت | (HL7 FHIR) |
| کد کشور / ارز / تاریخ | (ISO 3166) / (ISO 4217) / (ISO 8601) |
| صنعت | (Asset Administration Shell)، (ECLASS) |
| کاتالوگ و سیاست در فضای داده | (DCAT) و (ODRL) |

- این مفهوم در آگهی شغل آمده است: «طراحی (Informationsmodelle) برای اکوسیستم‌های داده».

## ۳. مدل داده (Data Model / Datenmodell)

مدل داده پیاده‌سازی همان مفاهیم برای **یک فناوری مشخص** است، مثلاً جدول‌های (PostgreSQL). یک مدل اطلاعاتی می‌تواند چند مدل داده داشته باشد، مثلاً جدول (SQL)، فایل (Excel) و (JSON Schema).

| جزء | ارزیابی |
|---|---|
| روابط (Relations) | ✅ جزء مدل داده. با کلید اصلی (PK) و کلید خارجی (FK) پیاده می‌شود. رابطه‌ی چندبه‌چند با جدول واسط |
| انواع داده (Data Types) | ✅ جزء مدل داده: `INTEGER`، `BIGINT`، `NUMERIC`، `VARCHAR`، `CHAR`، `TEXT`، `BOOLEAN`، `DATE`، `TIMESTAMPTZ`، `JSONB`، `BYTEA` (معادل (BLOB)) |
| قیدها (Constraints) | ✅ جزء مدل داده: `NOT NULL`، `UNIQUE`، `CHECK`، `PRIMARY KEY`، `FOREIGN KEY`، و `DEFAULT` که در گرامر (PostgreSQL) کنار قیدها آمده |
| فراداده (Metadata) | ✅ جزء مدل داده: توضیح جدول و ستون، واحد، زمان ساخت، منبع، مجوز، نگاشت به مدل اطلاعاتی |
| (Endpoint) | ⚠️ جزء **مشخصات رابط (API Specification)** است، نه خود مدل داده. معمولاً کنار مدل داده در (OpenAPI) مستند می‌شود |

**نکته‌ی (SERIAL):** (SERIAL) قید نیست؛ یک میان‌بر نوشتاری است (عدد صحیح + شمارنده + مقدار پیش‌فرض). خودش یکتایی را تضمین نمی‌کند و باید (PRIMARY KEY) یا (UNIQUE) کنارش بیاید. آزمایش این نکته در `examples/sql/tests2.sql` است.

**نکته‌ی (IDENTITY):** شکل استاندارد (SQL) برای شمارنده‌ی خودکار `GENERATED ALWAYS AS IDENTITY` است. ورودی‌هایی که شکست می‌خورند هم شماره مصرف می‌کنند، پس شناسه‌ها ممکن است فاصله (Gap) داشته باشند.

کد کامل و خروجی‌های واقعی در پوشه‌های `examples/sql` و `examples/python` است.

## ۴. قالب داده و سریال‌سازی

- **سریال‌سازی (Serialization):** تبدیل داده‌ی داخل حافظه به متن یا بایت قابل‌ارسال. مثال: `json.dumps`.
- **(Deserialization):** عکس آن. مثال: `json.loads`.
- **(JSON-LD):** همان (JSON) است به‌اضافه‌ی `@context` که هر کلید را به یک تعریف مشترک وصل می‌کند. (Dataspace Protocol) از آن استفاده می‌کند.
- **تعامل‌پذیری (Interoperability):** یعنی داده نه‌فقط برسد، بلکه **با معنای یکسان** فهمیده شود.

## منابع
- [ISO/IEC 2382](https://www.iso.org/standard/63598.html)
- [RFC 3444](https://www.rfc-editor.org/rfc/rfc3444)
- [PostgreSQL Data Types](https://www.postgresql.org/docs/16/datatype.html)
- [PostgreSQL Constraints](https://www.postgresql.org/docs/16/ddl-constraints.html)
- [UBL](https://www.oasis-open.org/committees/ubl/) · [HL7 FHIR](https://hl7.org/fhir/)
