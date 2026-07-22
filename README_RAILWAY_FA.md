# Deploy کردن Qwen3-Coder-Next روی Modal از طریق Railway

هدف این روش: روی سیستم خودت Python/Modal نصب نکنی. Railway فقط دستور `modal deploy` را اجرا می‌کند و لینک Modal را از لاگ‌ها بهت می‌دهد.

> مهم: مدل روی Railway اجرا نمی‌شود. Railway فقط deployer است. GPU/H100 روی Modal مصرف می‌شود.

## پیش‌نیاز

1. یک اکانت Modal بساز.
2. در Modal برو به Settings / API Tokens و یک token بساز.
3. دو مقدار می‌گیری:

```text
MODAL_TOKEN_ID
MODAL_TOKEN_SECRET
```

## فایل‌های لازم

این پوشه شامل این فایل‌هاست:

```text
serve_qwen3_coder_next.py
requirements.txt
railway_start.sh
railway.toml
```

## روش با GitHub + Railway

### 1) این پوشه را در یک GitHub repo بگذار

محتویات پوشه `modal-qwen3-coder-next` را داخل یک repo جدید GitHub آپلود کن.

### 2) در Railway پروژه بساز

Railway → New Project → Deploy from GitHub Repo

repo را انتخاب کن.

### 3) Environment Variables در Railway

در Railway Variables این‌ها را اضافه کن:

```env
MODAL_TOKEN_ID=ak-xxxxxxxxxxxxxxxx
MODAL_TOKEN_SECRET=as-xxxxxxxxxxxxxxxx
```

### 4) Deploy

Railway خودش `railway.toml` را می‌خواند و این دستور را اجرا می‌کند:

```bash
bash railway_start.sh
```

در لاگ‌های Railway دنبال URL شبیه این بگرد:

```text
https://YOUR-APP--serve.modal.run
```

## اتصال به Free Claude Code

در `fcc-server` برو Admin UI:

```text
http://127.0.0.1:8082/admin
```

بعد در Model Config:

```text
LLAMACPP_BASE_URL = https://YOUR-APP--serve.modal.run/v1
MODEL = llamacpp/qwen3-coder-next
```

بعد:

```text
Validate → Apply
```

و اجرا:

```bash
fcc-claude
```

## بعد از گرفتن لینک

حتماً Railway service را Pause/Stop کن؛ چون کار Railway تمام شده و فقط credit Railway مصرف می‌کند.

Modal app همچنان deploy شده می‌ماند و وقتی endpoint را صدا بزنی، خودش GPU را بالا می‌آورد.

## اگر H100 موجود نبود

در فایل `serve_qwen3_coder_next.py` این خط را تغییر بده:

```python
gpu="H100",
```

به یکی از این‌ها:

```python
gpu="A100-80GB",
```

یا:

```python
gpu="H200",
```

بعد Railway را redeploy کن.

## نکات مهم

- اولین request خیلی کندتر است چون مدل 48.5GB دانلود/لود می‌شود.
- URL را عمومی نکن؛ هرکس استفاده کند credit Modal تو مصرف می‌شود.
- رایگان نامحدود نیست؛ فقط تا سقف credit Modal.
- ساخت اکانت‌های متعدد برای دور زدن quota معمولاً خلاف قوانین سرویس‌هاست.
