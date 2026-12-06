
SHELL=/bin/bash

MODEL_FOLDER := /mnt/model_1
MODEL_NAME := Qwen4-35B-A3B
MODEL_TYPE := GGUF
MODEL_SIZE := UD-IQ4_XS
MMPROJ_TYPE := mmproj-BF16.gguf


# --port -> int
export PORT := 8080
# --n-predict -> int
export N_PREDICT := 200
# --reasoning-budget -> int
export REASONING_BUDGET := 0
# --reasoning type-> bool
export REASONING := off
# llama-server path type-> str
export LLAMA_SERVER := /mnt/model_1/llama.cpp/build/bin/llama-server
# --model type-> str
export MODEL := $(MODEL_FOLDER)/$(MODEL_NAME)-$(MODEL_TYPE)/$(MODEL_SIZE)/$(MODEL_NAME)-$(MODEL_SIZE)-00001-of-00002.gguf
# --mmproj type-> str
export MMPROJ := $(MODEL_FOLDER)/$(MODEL_NAME)-$(MODEL_TYPE)/$(MMPROJ_TYPE)
# --model-draft type-> str
export MDRAFT := $(MODEL_FOLDER)/$(MODEL_NAME)-$(MODEL_TYPE)/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf




run:
	@uv run benchmark-llama-cpp

clean:
	find . -not -path "./.venv/*" \( -name "__pycache__" \) -exec rm -rf {} \;

draft:
	@uv run draft/draft.py

debug:
	pdb draft/draft.py

.PHONY: clean run draft
