"""Admin configuration manifest."""

from free_claude_code.config.provider_catalog import PROVIDER_CATALOG
from free_claude_code.config.reasoning import (
    FALLBACK_REASONING_PREFERENCES,
    ROOT_REASONING_PREFERENCES,
    ROUTE_REASONING_PREFERENCES,
    ReasoningPreference,
)

from .provider_manifest import provider_field_specs
from .specs import ConfigFieldSpec, ConfigOptionSpec, ConfigSectionSpec


def _reasoning_options(
    preferences: tuple[ReasoningPreference, ...],
) -> tuple[ConfigOptionSpec, ...]:
    labels = {
        ReasoningPreference.INHERIT: "沿用預設",
        ReasoningPreference.OFF: "關閉",
        ReasoningPreference.CLIENT: "依用戶端",
        ReasoningPreference.LOW: "低",
        ReasoningPreference.MEDIUM: "中",
        ReasoningPreference.HIGH: "高",
        ReasoningPreference.XHIGH: "極高",
        ReasoningPreference.MAX: "最高",
    }
    return tuple(
        ConfigOptionSpec(preference.value, labels[preference])
        for preference in preferences
    )


SECTIONS: tuple[ConfigSectionSpec, ...] = (
    ConfigSectionSpec(
        "providers",
        "供應商",
        "供應商金鑰、本機端點與代理伺服器設定。",
    ),
    ConfigSectionSpec(
        "models",
        "模型路由",
        "同時選擇模型與推理強度。各等級的覆寫設定可沿用預設值。",
    ),
    ConfigSectionSpec(
        "runtime",
        "執行環境",
        "伺服器 API 權杖、速率限制、逾時與程序設定。",
    ),
    ConfigSectionSpec(
        "messaging",
        "訊息平台",
        "Discord、Telegram、CLI 工作區與工作階段設定。",
    ),
    ConfigSectionSpec(
        "voice",
        "語音",
        "語音訊息轉文字設定。",
    ),
    ConfigSectionSpec(
        "web_tools",
        "網路工具",
        "本機 Anthropic web_search 與 web_fetch 的行為。",
    ),
    ConfigSectionSpec(
        "diagnostics",
        "診斷",
        "記錄與除錯選項。",
        advanced=True,
    ),
    ConfigSectionSpec(
        "smoke",
        "冒煙測試",
        "選填的即時冒煙測試模型覆寫。",
        advanced=True,
    ),
)


_NON_PROVIDER_FIELDS: tuple[ConfigFieldSpec, ...] = (
    ConfigFieldSpec(
        "MODEL",
        "預設模型",
        "models",
        "model",
        description="沒有套用任何等級覆寫時所使用的供應商/模型。",
    ),
    ConfigFieldSpec(
        "MODEL_FABLE",
        "Fable 覆寫",
        "models",
        "optional_model",
        description="選擇 None 則 Fable 請求使用預設模型。",
    ),
    ConfigFieldSpec(
        "MODEL_OPUS",
        "Opus 覆寫",
        "models",
        "optional_model",
        description="選擇 None 則 Opus 請求使用預設模型。",
    ),
    ConfigFieldSpec(
        "MODEL_SONNET",
        "Sonnet 覆寫",
        "models",
        "optional_model",
        description="選擇 None 則 Sonnet 請求使用預設模型。",
    ),
    ConfigFieldSpec(
        "MODEL_HAIKU",
        "Haiku 覆寫",
        "models",
        "optional_model",
        description="選擇 None 則 Haiku 請求使用預設模型。",
    ),
    ConfigFieldSpec(
        "MODEL_FALLBACKS",
        "備援模型",
        "models",
        "model_list",
        options=_reasoning_options(FALLBACK_REASONING_PREFERENCES),
        description=(
            "當所選的供應商/模型在開始輸出前失敗時，依序嘗試這些模型。適用於所有用戶端。一個請求可能會送到多個供應商，並在每個供應商消耗用量。原生 Anthropic Messages 請求只會以其他 Anthropic 模型作為備援。"
        ),
    ),
    ConfigFieldSpec(
        "REASONING_POLICY",
        "預設推理強度",
        "models",
        "select",
        options=_reasoning_options(ROOT_REASONING_PREFERENCES),
        description=(
            "供沿用預設的路由與直接指定供應商/模型的請求使用。「依用戶端」會保留 CLI 的推理強度。原生 Anthropic 主要請求使用用戶端的思考控制。"
        ),
    ),
    ConfigFieldSpec(
        "REASONING_FABLE",
        "Fable 推理強度",
        "models",
        "select",
        options=_reasoning_options(ROUTE_REASONING_PREFERENCES),
    ),
    ConfigFieldSpec(
        "REASONING_OPUS",
        "Opus 推理強度",
        "models",
        "select",
        options=_reasoning_options(ROUTE_REASONING_PREFERENCES),
    ),
    ConfigFieldSpec(
        "REASONING_SONNET",
        "Sonnet 推理強度",
        "models",
        "select",
        options=_reasoning_options(ROUTE_REASONING_PREFERENCES),
    ),
    ConfigFieldSpec(
        "REASONING_HAIKU",
        "Haiku 推理強度",
        "models",
        "select",
        options=_reasoning_options(ROUTE_REASONING_PREFERENCES),
    ),
    ConfigFieldSpec(
        "PROXY_AUTH_ENABLED",
        "要求 API 驗證",
        "runtime",
        "boolean",
        restart_required=True,
        description="在 FCC API 路由上要求使用保留的 API/CLI 權杖。",
    ),
    ConfigFieldSpec(
        "ANTHROPIC_AUTH_TOKEN",
        "API/CLI 驗證權杖",
        "runtime",
        "secret",
        secret=True,
        restart_required=True,
        description=("保留的非空權杖，會傳給每個代理工具。可以停用驗證而不清除權杖。"),
    ),
    ConfigFieldSpec(
        "PROVIDER_RATE_LIMIT",
        "供應商速率限制",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "PROVIDER_RATE_WINDOW",
        "供應商速率時間窗",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "PROVIDER_MAX_CONCURRENCY",
        "供應商最大並行數",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "PROVIDER_MAX_ATTEMPTS",
        "供應商最大嘗試次數",
        "runtime",
        "number",
        description=(
            "單一請求對每個模型的總嘗試次數（含第一次）。重試、串流中途續傳與模型探索都會計入。"
        ),
    ),
    ConfigFieldSpec(
        "HTTP_READ_TIMEOUT",
        "HTTP 讀取逾時",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "HTTP_WRITE_TIMEOUT",
        "HTTP 寫入逾時",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "HTTP_CONNECT_TIMEOUT",
        "HTTP 連線逾時",
        "runtime",
        "number",
    ),
    ConfigFieldSpec(
        "HOST",
        "伺服器主機",
        "runtime",
        restart_required=True,
    ),
    ConfigFieldSpec(
        "PORT",
        "伺服器連接埠",
        "runtime",
        "number",
        restart_required=True,
    ),
    ConfigFieldSpec(
        "FCC_OPEN_BROWSER",
        "啟動時開啟管理介面",
        "runtime",
        "boolean",
        description="下次 fcc-server 啟動且狀態正常後，自動開啟管理介面。",
    ),
    ConfigFieldSpec(
        "MESSAGING_PLATFORM",
        "訊息平台",
        "messaging",
        "select",
        options=("telegram", "discord", "none"),
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "MESSAGING_RATE_LIMIT",
        "訊息速率限制",
        "messaging",
        "number",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "MESSAGING_RATE_WINDOW",
        "訊息速率時間窗",
        "messaging",
        "number",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "TELEGRAM_BOT_TOKEN",
        "Telegram Bot 權杖",
        "messaging",
        "secret",
        secret=True,
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "ALLOWED_TELEGRAM_USER_ID",
        "允許的 Telegram 使用者 ID",
        "messaging",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "TELEGRAM_PROXY_URL",
        "Telegram 代理伺服器網址",
        "messaging",
        "secret",
        secret=True,
        session_sensitive=True,
        description="選填，僅供 Telegram 使用的代理伺服器，例如 socks5://127.0.0.1:1080。",
    ),
    ConfigFieldSpec(
        "DISCORD_BOT_TOKEN",
        "Discord Bot 權杖",
        "messaging",
        "secret",
        secret=True,
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "ALLOWED_DISCORD_CHANNELS",
        "允許的 Discord 頻道",
        "messaging",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "ALLOWED_DIR",
        "允許的目錄",
        "messaging",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "MAX_MESSAGE_LOG_ENTRIES_PER_CHAT",
        "每個聊天最多追蹤的訊息數",
        "messaging",
        "number",
        advanced=True,
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "VOICE_NOTE_ENABLED",
        "語音訊息",
        "voice",
        "boolean",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "WHISPER_DEVICE",
        "Whisper 運算裝置",
        "voice",
        "select",
        options=("cpu", "cuda", "nvidia_nim"),
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "WHISPER_MODEL",
        "Whisper 模型",
        "voice",
        session_sensitive=True,
    ),
    ConfigFieldSpec(
        "ENABLE_WEB_SERVER_TOOLS",
        "網路伺服器工具",
        "web_tools",
        "boolean",
        description=(
            "讓 Claude Code 透過 FCC 使用 WebSearch，並允許強制使用本機網路工具。停用即可禁止本機上網。"
        ),
    ),
    ConfigFieldSpec(
        "WEB_FETCH_ALLOWED_SCHEMES",
        "允許的網頁擷取協定",
        "web_tools",
    ),
    ConfigFieldSpec(
        "WEB_FETCH_ALLOW_PRIVATE_NETWORKS",
        "允許私人網路",
        "web_tools",
        "boolean",
    ),
    ConfigFieldSpec(
        "LOG_LEVEL",
        "記錄等級",
        "diagnostics",
        "select",
        options=("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"),
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "DEBUG_PLATFORM_EDITS",
        "除錯：平台編輯",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "DEBUG_SUBAGENT_STACK",
        "除錯：子代理堆疊",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "LOG_RAW_API_PAYLOADS",
        "記錄原始 API 酬載",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "LOG_RAW_SSE_EVENTS",
        "記錄原始 SSE 事件",
        "diagnostics",
        "boolean",
        advanced=True,
    ),
    ConfigFieldSpec(
        "LOG_API_ERROR_TRACEBACKS",
        "記錄 API 錯誤追蹤",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "LOG_RAW_MESSAGING_CONTENT",
        "記錄原始訊息內容",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "LOG_RAW_CLI_DIAGNOSTICS",
        "記錄原始 CLI 診斷資訊",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "LOG_MESSAGING_ERROR_DETAILS",
        "記錄訊息錯誤詳情",
        "diagnostics",
        "boolean",
        advanced=True,
        restart_required=True,
    ),
    ConfigFieldSpec(
        "FCC_SMOKE_MODEL_MISTRAL_REASONING",
        "冒煙測試 Mistral 推理模型",
        "smoke",
        advanced=True,
    ),
    ConfigFieldSpec(
        "FCC_SMOKE_NIM_MODELS",
        "冒煙測試 NIM 模型",
        "smoke",
        advanced=True,
    ),
    ConfigFieldSpec(
        "FCC_SMOKE_NIM_EXTRA_MODELS",
        "冒煙測試 NIM 額外模型",
        "smoke",
        advanced=True,
    ),
    ConfigFieldSpec(
        "FCC_SMOKE_OPENROUTER_FREE_MODELS",
        "冒煙測試 OpenRouter 免費模型",
        "smoke",
        advanced=True,
    ),
    ConfigFieldSpec(
        "FCC_SMOKE_OPENROUTER_FREE_EXTRA_MODELS",
        "冒煙測試 OpenRouter 免費額外模型",
        "smoke",
        advanced=True,
    ),
)


def _catalog_smoke_fields() -> tuple[ConfigFieldSpec, ...]:
    return tuple(
        ConfigFieldSpec(
            key=f"FCC_SMOKE_MODEL_{provider_id.upper()}",
            label=f"冒煙測試 {descriptor.display_name} 模型",
            section_id="smoke",
            advanced=True,
        )
        for provider_id, descriptor in PROVIDER_CATALOG.items()
    )


FIELDS: tuple[ConfigFieldSpec, ...] = (
    *provider_field_specs(),
    *_NON_PROVIDER_FIELDS,
    *_catalog_smoke_fields(),
)
FIELD_BY_KEY = {field.key: field for field in FIELDS}
