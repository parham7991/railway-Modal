# اجرای Qwen3-Coder-Next روی Modal Free Credits + H100 و اتصال به Free Claude Code

این راهنما Qwen3-Coder-Next را با `llama.cpp` روی Modal اجرا می‌کند و یک endpoint سازگار با OpenAI می‌دهد.

> هشدار: رایگان نامحدود واقعی نیست. Modal معمولاً اعتبار رایگان ماهانه می‌دهد. وقتی credit تمام شد باید صبر کنی تا reset شود یا پلن/سرویس دیگری استفاده کنی. ساخت اکانت‌های متعدد برای دور زدن محدودیت‌ها معمولاً خلاف قوانین سرویس‌هاست.

## 1) نصب Modal روی سیستم خودت

```bash
python -m pip install -U modal
modal setup
```

## 2) Deploy

از داخل همین پوشه اجرا کن:

```bash
modal deploy serve_qwen3_coder_next.py
```

خروجی آخر یک URL می‌دهد شبیه:

```text
https://YOUR-APP--serve.modal.run
```

## 3) تست endpoint

```bash
curl https://YOUR-APP--serve.modal.run/v1/models
```

تست chat:

```bash
curl https://YOUR-APP--serve.modal.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-coder-next",
    "messages": [
      {"role": "user", "content": "Write a clean Python binary search function."}
    ],
    "temperature": 0.2,
    "max_tokens": 512
  }'
```

## 4) اتصال به free-claude-code

FCC را اجرا کن:

```bash
fcc-server
```

Admin UI را باز کن:

```text
http://127.0.0.1:8082/admin
```

در Model Config:

```text
LLAMACPP_BASE_URL = https://YOUR-APP--serve.modal.run/v1
MODEL = llamacpp/qwen3-coder-next
```

بعد:

```text
Validate → Apply
```

سپس:

```bash
fcc-claude
```

## 5) نکات مهم

- اولین request ممکن است چند دقیقه طول بکشد، چون مدل 48.5GB دانلود/لود می‌شود.
- `scaledown_window=60` یعنی حدود 60 ثانیه بعد از آخرین request کانتینر می‌خوابد تا credit نسوزد.
- endpoint عمومی است؛ URL را جایی منتشر نکن چون هر کسی استفاده کند credit تو مصرف می‌شود.
- اگر H100 در دسترس نبود، در فایل `serve_qwen3_coder_next.py` مقدار `gpu="H100"` را به `gpu="A100-80GB"` یا `gpu="H200"` تغییر بده.
- کانتکست را روی 32768 گذاشته‌ایم. 256K به VRAM/KV cache خیلی بیشتری نیاز دارد.

## مدل‌های جایگزین سبک‌تر

اگر Qwen3-Coder-Next روی credit تو سنگین بود، مدل سبک‌تر و ارزان‌تر:

```text
qwen3-coder:30b
qwen2.5-coder:32b
qwen2.5-coder:14b
```

اما بهترین انتخاب برای یک H100 و coding agent معمولاً همین `qwen3-coder-next` است.
