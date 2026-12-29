Last updated: 2026-12-05

# مكتبة minimalmodbus للغة APL

مكتبة minimalmodbus للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minimalmodbus`.

## التثبيت

```
عمار مكتبة تحميل minimalmodbus
```

أو من داخل مشروعك:

```apl
استورد minimalmodbus
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minimalmodbus`، فلازم تكون متسطبة:

```
pip install minimalmodbus
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 24، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيمالمودبوس_سلاف_ديفيك_بوسي_خطأ` | `minimalmodbus.SlaveDeviceBusyError` | دالة |
| `مينيمالمودبوس_سلاف_ريبورتيد_استثناء` | `minimalmodbus.SlaveReportedException` | دالة |
| `مينيمالمودبوس_لوكال_يتشو_خطأ` | `minimalmodbus.LocalEchoError` | دالة |
| `مينيمالمودبوس_ماستير_ريبورتيد_استثناء` | `minimalmodbus.MasterReportedException` | دالة |
| `مينيمالمودبوس_مودبوس_استثناء` | `minimalmodbus.ModbusException` | دالة |
| `مينيمالمودبوس_نو_ريسبونس_خطأ` | `minimalmodbus.NoResponseError` | دالة |
| `مينيمالمودبوس_نيجاتيف_اكنوليدج_خطأ` | `minimalmodbus.NegativeAcknowledgeError` | دالة |
| `مينيمالمودبوس_يليجال_ريكويست_خطأ` | `minimalmodbus.IllegalRequestError` | دالة |
| `مينيمالمودبوس_ينسترومينت` | `minimalmodbus.Instrument` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_بيت` | `minimalmodbus.Instrument.read_bit` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_بيتس` | `minimalmodbus.Instrument.read_bits` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_ريجيستير` | `minimalmodbus.Instrument.read_register` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_ريجيستيرس` | `minimalmodbus.Instrument.read_registers` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_عشري` | `minimalmodbus.Instrument.read_float` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_لونج` | `minimalmodbus.Instrument.read_long` | دالة |
| `مينيمالمودبوس_ينسترومينت_اقرأ_نص` | `minimalmodbus.Instrument.read_string` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_بيت` | `minimalmodbus.Instrument.write_bit` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_بيتس` | `minimalmodbus.Instrument.write_bits` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_ريجيستير` | `minimalmodbus.Instrument.write_register` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_ريجيستيرس` | `minimalmodbus.Instrument.write_registers` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_عشري` | `minimalmodbus.Instrument.write_float` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_لونج` | `minimalmodbus.Instrument.write_long` | دالة |
| `مينيمالمودبوس_ينسترومينت_اكتب_نص` | `minimalmodbus.Instrument.write_string` | دالة |
| `مينيمالمودبوس_ينفاليد_ريسبونس_خطأ` | `minimalmodbus.InvalidResponseError` | دالة |
| `مينيمالمودبوس_MODE_ASCII` | `minimalmodbus.MODE_ASCII` | ثابت |
| `مينيمالمودبوس_MODE_RTU` | `minimalmodbus.MODE_RTU` | ثابت |
| `مينيمالمودبوس_بيتيوردير_BIG` | `minimalmodbus.BYTEORDER_BIG` | ثابت |
| `مينيمالمودبوس_بيتيوردير_BIG_SWAP` | `minimalmodbus.BYTEORDER_BIG_SWAP` | ثابت |
| `مينيمالمودبوس_بيتيوردير_ليتل` | `minimalmodbus.BYTEORDER_LITTLE` | ثابت |
| `مينيمالمودبوس_بيتيوردير_ليتل_SWAP` | `minimalmodbus.BYTEORDER_LITTLE_SWAP` | ثابت |
