import subprocess

import modal

# Modal app name shown in the Modal dashboard
app = modal.App("qwen3-coder-next-llamacpp")

# Prebuilt llama.cpp CUDA server image. It contains llama-server.
# If this image tag changes in the future, use the latest llama.cpp CUDA server image from:
# https://github.com/ggml-org/llama.cpp/pkgs/container/llama.cpp
image = modal.Image.from_registry(
    "ghcr.io/ggml-org/llama.cpp:server-cuda",
    add_python="3.11",
)

# Persistent cache so the 48.5GB GGUF model is not downloaded again on every cold start.
cache = modal.Volume.from_name("qwen3-coder-next-cache", create_if_missing=True)

# Public GGUF repo/file on Hugging Face.
# Q4_K_M is the practical single-H100 choice.
MODEL_HF = "lmstudio-community/Qwen3-Coder-Next-GGUF:Qwen3-Coder-Next-Q4_K_M.gguf"
MODEL_ALIAS = "qwen3-coder-next"


@app.function(
    image=image,
    gpu="H100",
    volumes={"/root/.cache": cache},
    timeout=60 * 60,
    scaledown_window=60,  # scale down about 60s after the last request to save free credits
)
@modal.web_server(8000, startup_timeout=20 * 60)
def serve():
    """Serve Qwen3-Coder-Next as an OpenAI-compatible API using llama.cpp."""
    cmd = [
        "llama-server",
        "-hf",
        MODEL_HF,
        "--alias",
        MODEL_ALIAS,
        "--host",
        "0.0.0.0",
        "--port",
        "8000",
        # Start with 32K context. 256K context uses much more memory/KV cache.
        "-c",
        "32768",
        # Put all possible layers on the GPU.
        "-ngl",
        "999",
        # Keep parallelism low to avoid VRAM spikes.
        "--parallel",
        "1",
        # Good defaults for coding.
        "--temp",
        "0.2",
        "--top-p",
        "0.8",
    ]
    subprocess.Popen(cmd)
