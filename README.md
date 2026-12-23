# Inventory & Order Management System

מערכת Backend לניהול מלאי והזמנות עבור עסק קטן, שנבנתה ב-Python עם FastAPI ו-SQLite.

## מטרת המערכת
לאפשר לבעל עסק לנהל מוצרים ומלאי, לקוחות והזמנות, לעקוב אחר תנועות מלאי ולהפיק דוחות וגרפים.

## יכולות מרכזיות
- ניהול מוצרים: CRUD, חיפוש לפי שם, סינון לפי קטגוריה וטווח מחירים, מיון, מלאי נמוך.
- ניהול לקוחות: CRUD, בדיקת תקינות ויחידות דוא"ל, הזמנות של לקוח.
- ניהול הזמנות: יצירה (כולל כמה מוצרים), הפחתת מלאי אוטומטית, שמירת מחיר בזמן ההזמנה, ביטול עם החזרת מלאי, מכונת סטטוסים.
- ניהול מלאי: הוספה/הפחתה, מוצרים שאזלו, היסטוריית תנועות מלאי מלאה.
- דוחות: Pandas + NumPy, שלושה גרפי Matplotlib, ייצוא ל-CSV ו-Excel.
- ייבוא מוצרים מ-CSV ולקוחות מ-JSON, ייצוא מוצרים ל-CSV והזמנות ל-Excel.

## מבנה התיקיות
```text
main.py            נקודת כניסה ו-Exception handlers
database/          connection.py (חיבור + Transaction), database_setup.py (טבלאות), queries.py (כל ה-SQL)
models/            Product, Customer, Order, OrderItem, InventoryTransaction (OOP + Validation)
schemas/           מודלי Pydantic לבקשות ולתשובות
services/          הלוגיקה העסקית (ProductService, CustomerService, InventoryManager, OrderManager, ReportGenerator, ImportExportService)
routers/           נתיבי ה-API
analytics/         חישובי Pandas/NumPy וגרפים
utils/             validators, exceptions, logger
data/              קובצי דוגמה (CSV/JSON) ומסד SQLite
exports/           קבצים שמופקים על ידי המערכת
tests/             בדיקות Pytest (בונוס)
