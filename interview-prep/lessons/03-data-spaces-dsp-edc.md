# درس ۳: فضای داده، (Dataspace Protocol)، هویت، سیاست و (EDC)

خلاصه‌ی درس. کد و خروجی‌های واقعی در `examples/dataspace/` است.

## تعریف‌ها
- **حاکمیت داده (Data Sovereignty / Datensouveränität)**، طبق (IDS-RAM 4): «a natural person's or corporate entity's capability of being entirely self-determined with regard to its data».
- **فضای داده (Dataspace / Datenraum)**، طبق (ISO/IEC 20151) در واژگان (DSP): محیطی برای اشتراک داده‌ی مورد اعتماد، بر پایه‌ی چارچوب حاکمیتی، سیاست‌ها، مدل‌های معنایی، پروتکل‌های استاندارد و سرویس‌های کمکی.
- **نقش‌ها:** (Participant)، (Participant Agent)، (Connector)، (Catalog Service)، (Provider)، (Consumer)، (Credential Issuer)، (Dataspace Governance Authority).

## (Dataspace Protocol)
- سه پروتکل: (Catalog)، (Contract Negotiation)، (Transfer Process). پیام‌ها (JSON-LD) روی (HTTPS).
- مذاکره: `REQUESTED → AGREED → VERIFIED → FINALIZED`، یا `TERMINATED`. مسیر پیشنهاد متقابل: `OFFERED` و `ACCEPTED`.
- انتقال: `REQUESTED → STARTED → (SUSPENDED) → COMPLETED / TERMINATED`.
- خود داده را منتقل نمی‌کند؛ آن کار لایه‌ی داده (Data Plane) است.
- ناهمگام است: پاسخ‌ها به `callbackAddress` فرستاده می‌شوند.

## هویت: (DCP)
- مدل (Issuer / Holder / Verifier).
- شناسه‌ی هر شرکت‌کننده یک (DID) است، مثل `did:web:...`.
- (Self-Issued ID Token): یک (JWT) با `iss = sub = DID`، `aud`، `exp`، `jti`.
- (Verifiable Credential) را صادرکننده‌ی مورد اعتماد امضا می‌کند؛ (Verifiable Presentation) از (Credential Service) گرفته می‌شود.

## سیاست: (ODRL)
- قاعده: (permission / prohibition / duty) + (action) + (constraint: leftOperand, operator, rightOperand).
- کنترل دسترسی (Access Control) قبل از تحویل داده قابل اجراست. کنترل استفاده (Usage Control) بعد از تحویل، به اجرا در سمت مصرف‌کننده، قرارداد و حسابرسی وابسته است.

## (EDC)
- اجزا: (Control Plane)، (Data Plane) با (Data Plane Signaling)، (Federated Catalog)، (Identity Hub).
- (Management API) داخلی است؛ (DSP API) بیرونی.
- سه شیء: (Asset)، (PolicyDefinition)، (ContractDefinition) با (accessPolicy)، (contractPolicy) و (assetsSelector).
- اجرای واقعی نمونه‌های رسمی (EDC 0.18.1): `examples/edc-real-run/`.

## شبیه‌سازی آموزشی
`examples/dataspace/mini_dataspace.py` و `scenario.py`: همان جریان پیام‌ها با (Python). این کد (EDC) نیست.

## منابع
- [Dataspace Protocol](https://eclipse-dataspace-protocol-base.github.io/DataspaceProtocol/)
- [Decentralized Claims Protocol](https://github.com/eclipse-dataspace-dcp/decentralized-claims-protocol)
- [EDC documentation](https://eclipse-edc.github.io/documentation/for-adopters/)
- [EDC Samples](https://github.com/eclipse-edc/Samples)
- [ODRL Information Model](https://www.w3.org/TR/odrl-model/)
- [IDS-RAM 4: Data Sovereignty](https://docs.internationaldataspaces.org/ids-ram-4/perspectives-of-the-reference-architecture-model/4_perspectives/4_3_governance_perspective/4_3_6_data_sovereignty)
