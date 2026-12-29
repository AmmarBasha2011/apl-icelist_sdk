Last updated: 2026-12-08

# مكتبة icelist_sdk للغة APL

مكتبة icelist للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icelist`.

## التثبيت

```
عمار مكتبة تحميل icelist_sdk
```

أو من داخل مشروعك:

```apl
استورد icelist
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `icelist`، فلازم تكون متسطبة:

```
pip install icelist-sdk
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسيليست_أنواع_باج_كونتينت` | `icelist.types.PageContent` | دالة |
| `يسيليست_أنواع_باج_معلومات` | `icelist.types.PageInfo` | دالة |
| `يسيليست_أنواع_ريسينت_تشانج` | `icelist.types.RecentChange` | دالة |
| `يسيليست_أنواع_سيرتش_نتيجة` | `icelist.types.SearchResult` | دالة |
| `يسيليست_أنواع_كاتيجوري_ميمبير` | `icelist.types.CategoryMember` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت` | `icelist.client.IceListClient` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_أغلق` | `icelist.client.IceListClient.close` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_جلب_باج` | `icelist.client.IceListClient.get_page` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_جلب_باج_كونتينت` | `icelist.client.IceListClient.get_page_content` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_جلب_ريسينت_تشانجيس` | `icelist.client.IceListClient.get_recent_changes` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_جلب_كاتيجوري_ميمبيرس` | `icelist.client.IceListClient.get_category_members` | دالة |
| `يسيليست_كلينت_يك_قائمة_كلينت_سيرتش` | `icelist.client.IceListClient.search` | دالة |
| `يسيليست_يرورس_باج_نوت_فاوند_خطأ` | `icelist.errors.PageNotFoundError` | دالة |
| `يسيليست_يرورس_نيتورك_خطأ` | `icelist.errors.NetworkError` | دالة |
| `يسيليست_يرورس_يك_قائمة_API_خطأ` | `icelist.errors.IceListAPIError` | دالة |
| `يسيليست_يرورس_ينفاليد_باراميتير_خطأ` | `icelist.errors.InvalidParameterError` | دالة |
