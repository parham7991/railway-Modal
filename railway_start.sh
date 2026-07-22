#!/usr/bin/env bash
set -euo pipefail

echo "========================================"
echo "Deploying Qwen3-Coder-Next to Modal..."
echo "This Railway service is only a DEPLOYER. The GPU model will run on Modal, not Railway."
echo "========================================"

python -m pip install -U pip modal

# Deploy to Modal. The Modal web endpoint URL will be printed in these logs.
modal deploy serve_qwen3_coder_next.py 2>&1 | tee modal-deploy.log

echo "========================================"
echo "Modal deploy finished."
echo "Copy the https://...modal.run URL from the logs above."
echo "Then put it in Free Claude Code as:"
echo "  LLAMACPP_BASE_URL = https://YOUR-MODAL-URL/v1"
echo "  MODEL = llamacpp/qwen3-coder-next"
echo "After you copy the URL, STOP/PAUSE this Railway service to avoid wasting Railway credits."
echo "========================================"

# Keep Railway service healthy so you can open logs, but stop/pause it after copying the URL.
python - <<'PY'
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

port = int(os.environ.get("PORT", "8080"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(
            b"Modal deployer finished. Check Railway logs for the Modal URL. "
            b"You can stop/pause this Railway service now.\n"
        )

    def log_message(self, format, *args):
        return

print(f"Railway placeholder server listening on 0.0.0.0:{port}")
HTTPServer(("0.0.0.0", port), Handler).serve_forever()
PY
