"""Catalog-derived Admin provider fields."""

from dataclasses import replace
from typing import TypedDict

from free_claude_code.config.provider_catalog import PROVIDER_CATALOG

from .specs import ConfigFieldSpec


class ProviderFieldOverride(TypedDict, total=False):
    """Optional catalog-field presentation overrides."""

    label: str
    description: str
    restart_required: bool


_PROVIDER_FIELD_OVERRIDES: dict[str, ProviderFieldOverride] = {
    "ANTHROPIC_API_KEY": {
        "description": "Anthropic API 存取，用量另外計費。Messages 請求使用 Anthropic 工具與用戶端思考控制。原生備援會使用其他 Anthropic 模型。FCC 本機網路工具適用於相容路由。",
    },
    "OPENAI_API_KEY": {
        "label": "OpenAI API 金鑰",
        "description": "OpenAI Platform 的 API 金鑰，與 ChatGPT 登入分開。",
    },
    "OPENAI_PROXY": {
        "description": (
            "選填的網路代理伺服器，沒有使用就留空。用於 OpenAI 登入與 ChatGPT Codex 請求。變更後會重新啟動 FCC。"
        ),
        "restart_required": True,
    },
    "AZURE_OPENAI_API_KEY": {
        "description": "Azure OpenAI 資源的 API 金鑰。",
    },
    "AZURE_OPENAI_BASE_URL": {
        "description": (
            "資源專屬的 OpenAI v1 基礎網址，例如 https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/。"
        ),
    },
    "NVIDIA_NIM_API_KEY": {
        "label": "NVIDIA NIM API 金鑰",
        "description": "用於 NVIDIA NIM 聊天，以及選用的 NIM 語音轉文字。",
    },
    "MISTRAL_API_KEY": {
        "label": "Mistral API 金鑰",
        "description": (
            "Mistral La Plateforme（api.mistral.ai）；Experiment 方案為有速率限制的免費方案。"
        ),
    },
    "CODESTRAL_API_KEY": {
        "label": "Codestral API 金鑰",
        "description": (
            "Mistral Codestral 端點（codestral.mistral.ai），與 Mistral La Plateforme 的 ``MISTRAL_API_KEY`` 不同。程式碼/FIM 網域請參考 Mistral 文件。"
        ),
    },
    "OPENCODE_API_KEY": {
        "label": "OpenCode API 金鑰",
        "description": (
            "OpenCode Zen 精選閘道（opencode.ai/zen/v1）與 OpenCode Go 訂閱閘道（opencode.ai/zen/go/v1）；共用一組來自 opencode.ai/auth 的金鑰。"
        ),
    },
    "AI_GATEWAY_API_KEY": {
        "label": "Vercel AI Gateway API 金鑰",
        "description": (
            "Vercel AI Gateway API 金鑰，用於 ai-gateway.vercel.sh/v1 的 OpenAI 相容端點。"
        ),
    },
    "AWS_BEARER_TOKEN_BEDROCK": {
        "label": "Amazon Bedrock API 金鑰",
        "description": (
            "Amazon Bedrock Bearer API 金鑰，用於特定區域的 Mantle OpenAI 相容端點。"
        ),
    },
    "BEDROCK_BASE_URL": {
        "description": (
            "Amazon Bedrock Mantle OpenAI 基礎網址，區域需與 API 金鑰及所選模型相同。"
        ),
    },
    "HUGGINGFACE_API_KEY": {
        "label": "Hugging Face API 金鑰",
        "description": (
            "具備 Inference Providers 權限的 Hugging Face 權杖；語音訊息需要受限模型時，也用於下載本機 Whisper 模型。"
        ),
    },
    "COHERE_API_KEY": {
        "label": "Cohere API 金鑰",
        "description": "Cohere API 金鑰，用於 OpenAI 相容的 Compatibility API。",
    },
    "ZAI_API_KEY": {
        "label": "Z.ai API 金鑰",
        "description": (
            "Coding Plan（zai/...）與一般 API（zai_api/...）共用的 Z.ai 金鑰。所選模型的前綴決定使用 Coding Plan 額度或隨用隨付餘額。"
        ),
    },
    "FIREWORKS_API_KEY": {
        "label": "Fireworks API 金鑰",
        "description": "Fireworks AI 推論 API 金鑰。",
    },
    "NOVITA_API_KEY": {
        "label": "Novita AI API 金鑰",
        "description": (
            "Novita AI 的 OpenAI 相容 API 金鑰（在 [novita.ai/settings/key-management](https://novita.ai/settings/key-management) 建立）。"
        ),
    },
    "MINIMAX_API_KEY": {
        "label": "MiniMax API 金鑰",
        "description": (
            "MiniMax API 金鑰，用於 free_claude_code.api.minimax.io/v1 的 OpenAI 相容 Chat Completions API。"
        ),
    },
    "KIMI_CODE_API_KEY": {
        "label": "Kimi Code API 金鑰",
        "description": (
            "來自 kimi.com/code/console 的個人 Kimi Code 訂閱金鑰；與 Kimi API 平台上的 KIMI_API_KEY 點數分開。"
        ),
    },
    "CLOUDFLARE_API_TOKEN": {
        "label": "Cloudflare API 權杖",
        "description": (
            "用於帳戶範圍 AI REST 請求的 Cloudflare API 權杖，需搭配 CLOUDFLARE_ACCOUNT_ID 使用。"
        ),
    },
    "GEMINI_API_KEY": {
        "label": "Gemini API 金鑰",
        "description": (
            "Google AI Studio Gemini API 金鑰（Google AI Studio / Gemini API [OpenAI 相容](https://ai.google.dev/gemini-api/docs/openai)）；免費方案有各模型的速率限制，且在英國/瑞士/歐洲經濟區/歐盟以外地區，資料可能被用於改進服務。"
        ),
    },
    "GROQ_API_KEY": {
        "label": "Groq API 金鑰",
        "description": (
            "GroqCloud 的 OpenAI 相容 API 金鑰（[console.groq.com/keys](https://console.groq.com/keys)）；請參考 Groq [OpenAI 相容性文件](https://console.groq.com/docs/openai)。"
        ),
    },
    "CLINE_API_KEY": {
        "label": "Cline API 金鑰",
        "description": (
            "先訂閱 ClinePass，再到 app.cline.bot 的 Settings > API Keys 建立程式用 API 金鑰。這不是 Cline CLI 的受管帳號權杖。"
        ),
    },
    "XAI_API_KEY": {
        "label": "xAI API 金鑰",
        "description": ("xAI 的 OpenAI 相容 API 金鑰，用於 Grok 聊天與圖片理解模型。"),
    },
    "ALIBABA_CLOUD_API_KEY": {
        "description": (
            "阿里雲 Model Studio 隨用隨付 API 金鑰。請使用與基礎網址相同區域的金鑰。"
        ),
    },
    "ALIBABA_CLOUD_BASE_URL": {
        "description": (
            "選填，以 /compatible-mode/v1 結尾的 Model Studio OpenAI 相容基礎網址。預設為新加坡；使用其他區域的金鑰時，請設定對應的區域或工作區網址。"
        ),
    },
    "QWENCLOUD_API_KEY": {
        "label": "QwenCloud Token Plan API 金鑰",
        "description": (
            "專用的 QwenCloud Token Plan 金鑰（sk-sp-...）。Token Plan、Coding Plan 與隨用隨付金鑰使用不同端點，不能混用。"
        ),
    },
    "QWENCLOUD_CODING_API_KEY": {
        "label": "QwenCloud Coding Plan API 金鑰",
        "description": (
            "專用的 QwenCloud Coding Plan 金鑰（sk-sp-...），供個人互動式程式碼代理使用。Token Plan、Coding Plan 與隨用隨付金鑰使用不同端點，不能混用。"
        ),
    },
    "TOGETHER_API_KEY": {
        "label": "Together AI API 金鑰",
        "description": (
            "Together AI 的 OpenAI 相容 API 金鑰，用於無伺服器與專用聊天模型。"
        ),
    },
    "DEEPINFRA_API_KEY": {
        "label": "DeepInfra API 金鑰",
        "description": ("DeepInfra API 金鑰，用於 OpenAI 相容的聊天與推理模型。"),
    },
    "SILICONFLOW_API_KEY": {
        "label": "SiliconFlow API 金鑰",
        "description": (
            "SiliconFlow API 金鑰，用於 OpenAI 相容的聊天、推理與視覺模型。"
        ),
    },
    "NEBIUS_API_KEY": {
        "label": "Nebius Token Factory API 金鑰",
        "description": (
            "Nebius Token Factory API 金鑰，用於 OpenAI 相容的聊天、推理與支援工具的模型。"
        ),
    },
    "OPPER_API_KEY": {
        "label": "Opper API 金鑰",
        "description": (
            "Opper 閘道金鑰，用於其歐盟託管模型池中 OpenAI 相容的聊天、推理與支援工具的模型。"
        ),
    },
    "SCW_SECRET_KEY": {
        "label": "Scaleway API 金鑰",
        "description": (
            "Scaleway Generative APIs 私密金鑰，用於 OpenAI 相容的聊天與支援工具的模型。"
        ),
    },
    "CHUTES_API_KEY": {
        "label": "Chutes API 金鑰",
        "description": (
            "Chutes API 金鑰，用於 OpenAI 相容的聊天、推理與支援工具的模型。"
        ),
    },
    "FEATHERLESS_API_KEY": {
        "label": "Featherless AI API 金鑰",
        "description": (
            "Featherless AI API 金鑰，用於方案內可用的 OpenAI 相容聊天、推理與支援工具的模型。"
        ),
    },
    "SAMBANOVA_API_KEY": {
        "label": "SambaNova API 金鑰",
        "description": (
            "SambaNova Cloud 的 OpenAI 相容 API 金鑰（在 [cloud.sambanova.ai/apis](https://cloud.sambanova.ai/apis) 建立）。"
        ),
    },
    "CEREBRAS_API_KEY": {
        "label": "Cerebras API 金鑰",
        "description": (
            "Cerebras Inference API 金鑰（在 [Cloud Console](https://cloud.cerebras.ai) 建立）；請參考[快速入門](https://inference-docs.cerebras.ai/quickstart)與 [OpenAI 相容性](https://inference-docs.cerebras.ai/resources/openai)。"
        ),
    },
    "OLLAMA_API_KEY": {
        "description": (
            "Ollama API 金鑰，用於直接存取 ollama.com/v1 的 OpenAI 相容雲端服務。"
        ),
    },
    "TOKENROUTER_API_KEY": {
        "label": "TokenRouter API 金鑰",
        "description": (
            "TokenRouter 的 OpenAI 相容閘道 API 金鑰，用於 api.tokenrouter.com/v1。"
        ),
    },
    "NARAROUTE_API_KEY": {
        "label": "NaraRoute API 金鑰",
        "description": (
            "NaraRoute 的 OpenAI 相容閘道 API 金鑰，用於 router.bynara.id/v1。金鑰以 sk-nry- 開頭，可在 router.bynara.id/keys 建立。"
        ),
    },
    "LIGHTNING_API_KEY": {
        "label": "Lightning AI API 金鑰",
        "description": (
            "Lightning AI Model APIs 金鑰，用於 lightning.ai/api/v1 的 OpenAI 相容端點。可在 lightning.ai 的 Model APIs 建立。"
        ),
    },
    "ORCAROUTER_API_KEY": {
        "label": "OrcaRouter API 金鑰",
        "description": (
            "OrcaRouter 的 OpenAI 相容多供應商閘道 API 金鑰，用於 api.orcarouter.ai/v1。金鑰以 sk-orca- 開頭，可在 www.orcarouter.ai/console 建立。"
        ),
    },
    "ATLASCLOUD_API_KEY": {
        "label": "Atlas Cloud API 金鑰",
        "description": (
            "Atlas Cloud 的 OpenAI 相容多供應商閘道 API 金鑰，用於 api.atlascloud.ai/v1；可在 console.atlascloud.ai/api-keys 建立。"
        ),
    },
    "XKIRO_API_KEY": {
        "label": "xKiro API 金鑰",
        "description": (
            "xKiro API 金鑰，用於 api.xkiro.com/v1。可在 xkiro.com/dashboard/api/keys 建立。"
        ),
    },
    "AGNES_API_KEY": {
        "label": "Agnes AI API 金鑰",
        "description": (
            "Agnes AI 的 OpenAI 相容 API 金鑰，用於 apihub.agnes-ai.com/v1。"
        ),
    },
    "ZENMUX_API_KEY": {
        "label": "ZenMux API 金鑰",
        "description": (
            "ZenMux 的 OpenAI 相容閘道 API 金鑰，用於 zenmux.ai/api/v1。可在 zenmux.ai/platform/pay-as-you-go 建立。"
        ),
    },
    "WANDB_API_KEY": {
        "label": "W&B Inference API 金鑰",
        "description": (
            "W&B API 金鑰，用於 api.inference.wandb.ai/v1 的無伺服器推論。可在 [W&B 使用者設定](https://wandb.ai/settings) 建立。"
        ),
    },
    "EXPLABS_API_KEY": {
        "label": "Experiential Labs API 金鑰",
        "description": (
            "Experiential Labs 的 OpenAI 相容閘道 API 金鑰，用於 api.experientiallabs.ai/v1。金鑰格式為 xpl_ 加上 40 個十六進位字元，可在 platform.experientiallabs.ai/settings/api-keys 建立。"
        ),
    },
    "CHEAPER_INFERENCE_API_KEY": {
        "label": "Cheaper Inference API 金鑰",
        "description": (
            "Cheaper Inference 的 OpenAI 相容閘道 API 金鑰，用於 api.cheaperinference.com/v1。金鑰以 ci_live_ 開頭，可在 cheaperinference.com/signup 建立。"
        ),
    },
}


def provider_field_specs() -> tuple[ConfigFieldSpec, ...]:
    """Return provider fields generated from the provider catalog."""

    return (
        *_credential_field_specs(),
        *(
            ConfigFieldSpec(
                key=option.env,
                label=option.label,
                section_id="providers",
                provider_ids=(descriptor.provider_id,),
                description=option.description,
            )
            for descriptor in PROVIDER_CATALOG.values()
            for option in descriptor.options
        ),
        *_base_url_field_specs(),
        *_proxy_field_specs(),
    )


def _credential_field_specs() -> tuple[ConfigFieldSpec, ...]:
    specs: list[ConfigFieldSpec] = []
    seen_env_keys: set[str] = set()
    for descriptor in PROVIDER_CATALOG.values():
        if descriptor.credential_env is None:
            continue
        if descriptor.credential_env in seen_env_keys:
            continue
        seen_env_keys.add(descriptor.credential_env)
        specs.append(
            _with_override(
                ConfigFieldSpec(
                    key=descriptor.credential_env,
                    label=f"{descriptor.display_name} API 金鑰",
                    section_id="providers",
                    field_type="api_key_list",
                    provider_ids=tuple(
                        provider.provider_id
                        for provider in PROVIDER_CATALOG.values()
                        if provider.credential_env == descriptor.credential_env
                    ),
                    secret=True,
                )
            )
        )
    return tuple(specs)


def _base_url_field_specs() -> tuple[ConfigFieldSpec, ...]:
    specs: list[ConfigFieldSpec] = []
    for descriptor in PROVIDER_CATALOG.values():
        if descriptor.base_url_env is None:
            continue
        specs.append(
            _with_override(
                ConfigFieldSpec(
                    key=descriptor.base_url_env,
                    label=f"{descriptor.display_name} 基礎網址",
                    section_id="providers",
                    provider_ids=(descriptor.provider_id,),
                )
            )
        )
    return tuple(specs)


def _proxy_field_specs() -> tuple[ConfigFieldSpec, ...]:
    specs: list[ConfigFieldSpec] = []
    for descriptor in PROVIDER_CATALOG.values():
        if descriptor.proxy_env is None:
            continue
        specs.append(
            _with_override(
                ConfigFieldSpec(
                    key=descriptor.proxy_env,
                    label=f"{descriptor.display_name} 代理伺服器",
                    description="選填的網路代理伺服器。沒有使用就留空",
                    section_id="providers",
                    field_type="secret",
                    provider_ids=(descriptor.provider_id,),
                    secret=True,
                    advanced=True,
                )
            )
        )
    return tuple(specs)


def _with_override(spec: ConfigFieldSpec) -> ConfigFieldSpec:
    override = _PROVIDER_FIELD_OVERRIDES.get(spec.key)
    if override is None:
        return spec
    return replace(
        spec,
        label=override.get("label", spec.label),
        description=override.get("description", spec.description),
        restart_required=override.get("restart_required", spec.restart_required),
    )
