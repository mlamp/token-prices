# Provenance

Last full refresh: 2026-12-29. Eight rows could not be verified on that date and retain earlier dates. Rates are USD per million text tokens.

Use each model’s `as_of` as its verification date. `updated_at` records the catalog refresh, including retained historical rows. Sources confirm published availability, not access for every account.

First-party global/international list rates are preferred. Hosted-only entries use DeepInfra. Promotions and off-peak discounts are notes, not additional tiers. An omitted cache field or service means unknown or unavailable, never a zero price.

| Model | Source | Serving provider | Region / scope | Verified | Conditions |
| --- | --- | --- | --- | --- | --- |
| `claude-opus-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-opus-4-8` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Standard and Batch only; Fast was removed 2026-11-30. |
| `claude-sonnet-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-sonnet-4-6` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-haiku-4-5-20251001` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-fable-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-fable-5-1` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `gpt-5.6-luna` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.6-terra` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.6-sol` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Regular rates restored after the $4/$20 promotion. Long-context band applies to the full request. |
| `gpt-5.4` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.4-mini` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.3-codex` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Specialized pricing table; deprecated, shutdown 2027-04-01. |
| `chat-latest-07012026` | [Original aggregator](https://pricepertoken.com/) | Unspecified | Unspecified | Retained 2026-09-01; refresh unverified | Verification incomplete on 2026-10-07: official model documentation lists only the rolling chat-latest endpoint, not this snapshot. Retained dated entry; generic alias moved to the verified rolling endpoint. |
| `glm-5.3` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `glm-5.3-flash` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `glm-5.2` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `glm-4.7` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `deepseek-v4-pro` | [Pricing](https://api-docs.deepseek.com/quick_start/pricing/) | deepseek | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `deepseek-v3.2` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache and service factors from model metadata. |
| `qwen3.8-flash` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | global / Frankfurt | 2026-12-29 | Global USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-flash) publishes the cache rates. |
| `qwen3.8-27b` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | international / Singapore | 2026-12-29 | International USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-27b) publishes the cache rates. |
| `qwen3.8-max` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | global / Frankfurt | 2026-12-29 | Global USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max) publishes the cache rates. |
| `qwen3.8-2.4t-a95b` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | international / Singapore | 2026-12-29 | International USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-2-4t-a95b) publishes the cache rates. |
| `qwen3.7-flash` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | global / Frankfurt | 2026-12-29 | Global USD, documented context bands. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen3-7-flash) publishes the cache rates. |
| `kimi-k3` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API / Moonshot | global | 2026-12-29 | First-party Kimi API global USD list rates. Verified against published HTML table literals; pre-tax. Cache writes billed separately by 5-minute/1-hour TTL. |
| `kimi-k2.7-code` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API / Moonshot | global | 2026-12-29 | First-party Kimi API global USD list rates. Verified against published HTML table literals; pre-tax. HighSpeed is a separately priced endpoint and is not inferred as a service tier. Closed to new users from 2026-10-31; planned retirement by end of December 2026. Published Batch prices take precedence over inferred factors. |
| `kimi-k2.5` | [Original aggregator](https://pricepertoken.com/) | Unspecified | Unspecified | Retained 2026-09-01; refresh unverified | Verification incomplete on 2026-10-07: first-party pricing page returned HTTP 403; prior rates, context and availability retained. Serving provider and region of prior rates are unspecified. |
| `grok-4.5` | [Pricing](https://docs.x.ai/developers/models/grok-4.5) | xai | us-east-1 | 2026-12-29 | Regular USD list prices; Batch 20% below standard. |
| `grok-4.6` | [Pricing](https://docs.x.ai/developers/models/grok-4.6) | xai | us-east-1 | 2026-12-29 | Regular USD list prices; Batch 20% below standard. |
| `grok-4.3` | [Pricing](https://docs.x.ai/developers/models/grok-4.3) | xai | us-east-1 | 2026-12-29 | Regular USD list prices; text input and text output. |
| `gemini-3.6-flash` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | google | global | 2026-12-29 | Regular baseline effective 2027-01-01. Through 2026-12-31 token rates are discounted 50%; promotion is not structured. Cache storage and grounding are additional charges. gemini-3.5-flash automatically routes to this model and is billed at these rates. |
| `gemini-3.1-pro-preview` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | google | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `gemini-3-pro-preview` | [Original aggregator](https://pricepertoken.com/) | Unspecified | Unspecified | Retained 2026-09-01; refresh unverified | Retired 2026-03-09; historical rates retained. Pricing verification incomplete on 2026-10-07: removed from current pricing page. |
| `gemini-3.5-flash-lite` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | google | global | 2026-12-29 | Text input/output rates. Cache storage and grounding are additional charges. |
| `gemma-4-31b-it` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache and service factors from model metadata. |
| `llama-4-scout` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache and service factors from model metadata. |
| `llama-3.3-70b` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache and service factors from model metadata. |
| `llama-3.1-8b` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache and service factors from model metadata. |
| `gpt-6-astra` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-6.1-sol` | [Pricing markdown](https://developers.openai.com/api/docs/pricing.md) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. Ultrafast supports global processing and US/EU data residency; listed rates exclude regional uplifts. |
| `gpt-6-sol` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-6-luna` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.5` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.5-pro` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.4-nano` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `gpt-5.4-pro` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Global processing. Regional/FedRAMP uplifts excluded. Long-context band applies to the full request. |
| `claude-opus-5-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `claude-sonnet-5-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Cache read decreased to $0.10 standard / $0.05 batch per million tokens. |
| `deepseek-v4.1-flash` | [Pricing](https://api-docs.deepseek.com/quick_start/pricing/) | deepseek | global | 2026-12-29 | Flash endpoints serve DeepSeek-V4.1-Flash-1214. Peak list price; off-peak rates are 50% lower and are not structured. |
| `glm-5.3-flashx` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `glm-4.7-flashx` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices; text input and text output. |
| `grok-4.7` | [Pricing](https://docs.x.ai/developers/models/grok-4.7) | xai | us-east-1 | 2026-12-29 | Regular USD list prices; Batch 20% below standard. |
| `grok-4.20-0309-reasoning` | [Pricing](https://docs.x.ai/developers/models/grok-4.20-beta) | xai | us-east-1 | 2026-12-29 | Regular USD list prices; text input and text output. |
| `grok-build-0.1` | [Pricing](https://docs.x.ai/developers/models/grok-build-0.1) | xai | us-east-1 | 2026-10-07 | End of life 2026-11-19 per [release notes](https://docs.x.ai/developers/release-notes); historical rates retained. |
| `gemini-3.8-flash` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | google | global | 2026-12-29 | Regular baseline effective 2027-01-01. Through 2026-12-31 token rates are discounted 50%; promotion is not structured. Cache storage and grounding are additional charges. gemini-3.7-flash automatically routes to this model and is billed at these rates. |
| `gemini-3.1-flash-lite` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | google | global | 2026-12-29 | Regular USD list prices; text input and text output. |
| `mistral-large-4` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Standard global USD list rates; generally available. [ID and context](https://docs.mistral.ai/models/mistral-large-4-0). |
| `mistral-large-2512` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-10-07 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/mistral-large-3-25-12 |
| `mistral-medium-3-5` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-10-07 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/mistral-medium-3-5-26-04 |
| `mistral-small-2603` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/mistral-small-4-0-26-03 |
| `ministral-14b-2512` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/ministral-3-14b-25-12 |
| `ministral-8b-2512` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/ministral-3-8b-25-12 |
| `ministral-3b-2512` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/ministral-3-3b-25-12 |
| `codestral-2508` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-10-07 | Standard USD; model IDs and limits: https://docs.mistral.ai/models/codestral-25-08 |
| `command-a-03-2025` | [Pricing](https://docs.cohere.com/docs/command-a) | cohere | global | 2026-10-07 | Paid production API token rates; no public cache price. |
| `command-r7b-12-2024` | [Pricing](https://docs.cohere.com/docs/command-r7b) | cohere | global | 2026-12-29 | Paid production API token rates from https://cohere.com/pricing; no public cache price. |
| `command-r-08-2024` | [Pricing](https://docs.cohere.com/docs/command-r) | cohere | global | 2026-12-29 | Paid production API token rates from https://cohere.com/pricing; no public cache price. |
| `command-r-plus-08-2024` | [Pricing](https://docs.cohere.com/docs/command-r-plus) | cohere | global | 2026-12-29 | Paid production API token rates from https://cohere.com/pricing; no public cache price. |
| `c4ai-aya-expanse-32b` | [Pricing](https://docs.cohere.com/docs/models) | cohere | global | 2026-12-29 | Paid production API token rates. Aya rate source: https://cohere.com/pricing |
| `chat-latest` | [Pricing](https://developers.openai.com/api/docs/pricing) | openai | global | 2026-12-29 | Rolling ChatGPT Instant endpoint; [ID and context](https://developers.openai.com/api/docs/models/chat-latest). |
| `claude-haiku-5-5` | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | anthropic | global | 2026-12-29 | Standard input/output $0.10/$0.50 through 100,000 input tokens; $0.50/$2.50 above that boundary. Batch halves rates. [ID/context](https://platform.claude.com/docs/en/models/haiku-5-5/overview). |
| `kimi-k2.6` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API / Moonshot | global | 2026-12-29 | First-party Kimi API global USD list rates; pre-tax. Batch rates are transcribed directly from the published table. Cache-write prices are not published for this endpoint. Closed to new users from 2026-10-31; planned retirement by end of December 2026. Published Batch prices take precedence over inferred factors. |
| `kimi-k2.7-code-highspeed` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API / Moonshot | global | 2026-12-29 | First-party Kimi API global USD list rates; pre-tax. Separately priced HighSpeed endpoint serving Kimi K2.7 Code. Batch support and cache-write prices are not published for this endpoint. Closed to new users from 2026-10-31; planned retirement by end of December 2026. Published Batch prices take precedence over inferred factors. |

| `gpt-6.1-terra` | [Pricing](https://developers.openai.com/api/docs/pricing.md) | OpenAI | global / international USD | 2026-12-29 | Global USD. Long-context band applies to the full request above 272,000 input tokens. Cache writes use 30m or 12h retention; regional uplifts excluded. |
| `kimi-k3.1-pro` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API | global / international USD | 2026-12-29 | First-party global pre-tax USD. Highspeed is a separate endpoint; cache TTL defaults to 5m. |
| `kimi-k3.1-pro-highspeed` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API | global / international USD | 2026-12-29 | First-party global pre-tax USD. Highspeed is a separate endpoint; cache TTL defaults to 5m. |
| `glm-5.3-flashx-legal` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | global / international USD | 2026-12-29 | Z.AI international USD list rates. Temporary free cache storage is not a token cache-write price. |

| `claude-fable-5-2` | [Specifications and pricing](https://platform.claude.com/docs/en/models/fable-5-2/overview) | Anthropic | global USD | 2026-12-29 | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing): full 1M context, Batch 50%, Fast 2x including caches. |
| `claude-mythos-5-2` | [Specifications and pricing](https://platform.claude.com/docs/en/models/fable-5-2/overview) | Anthropic | global USD | 2026-12-29 | Same specifications/pricing as Fable 5.2; organization verification required. |
| `gemini-4-carbon` | [Specifications and pricing](https://aistudio.google.com/docs/pricing) | Google Gemini API | global USD | 2026-12-29 | Regular rates; implicit caching only. gemini-4-argon requests from existing projects route here from 2026-12-15. [Unified context](https://aistudio.google.com/docs/models/gemini-4-carbon). |
| `gemini-4-hydrogen` | [Specifications and pricing](https://aistudio.google.com/docs/pricing) | Google Gemini API | global USD | 2026-12-29 | Regular global rates; implicit caching only. [Unified context](https://aistudio.google.com/docs/models/gemini-4-hydrogen). |
| `gpt-6-cyber` | [Specifications and pricing](https://developers.openai.com/api/docs/models/gpt-6-cyber) | OpenAI | global USD | 2026-12-29 | Daybreak Red access required. Short/long rates include both cache-write retentions; other services unpublished. |
| `claude-opus-5-6` | [Specifications and pricing](https://platform.claude.com/docs/en/models/opus-5-6/overview) | Anthropic | global USD | 2026-12-29 | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing): full 1M context, Batch 50%, cache read 0.05x input. Fast rates apply only on Claude Models on Google Cloud (Anthropic managed), per [Fast availability](https://platform.claude.com/docs/en/build-with-claude/fast-mode#feature-availability). |
| `claude-sonnet-5-6` | [Specifications and pricing](https://platform.claude.com/docs/en/models/sonnet-5-6/overview) | Anthropic | global USD | 2026-12-29 | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing): full 1M context, Batch 50%, cache read 0.05x input. |
| `gpt-6.3-astra` | [Pricing markdown](https://developers.openai.com/api/docs/pricing.md) | OpenAI | global USD | 2026-12-29 | [ID and context](https://developers.openai.com/api/docs/models/gpt-6.3-astra). Batch only; no Flex or Ultrafast. |
| `gpt-6.2-astra` | [Pricing markdown](https://developers.openai.com/api/docs/pricing.md) | OpenAI | global USD | 2026-12-29 | [ID and context](https://developers.openai.com/api/docs/models/gpt-6.2-astra). Batch only; no Flex. Ultrafast regular rates (6x Standard) start 2027-03-01; 3x promotion until then. |
| `gpt-6.2-sol` | [Pricing markdown](https://developers.openai.com/api/docs/pricing.md) | OpenAI | global USD | 2026-12-29 | [ID and context](https://developers.openai.com/api/docs/models/gpt-6.2-sol). Batch only; no Flex. Ultrafast regular rates (6x Standard) start 2027-03-01; 3x promotion until then. |
| `gpt-6.2-cyber` | [Specifications and pricing](https://developers.openai.com/api/docs/models/gpt-6.2-cyber) | OpenAI | global USD | 2026-12-29 | Daybreak Red access and approval required. Short/long rates include both cache-write retentions; other services unpublished. |
| `gemini-4-neon` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | Google Gemini API | global USD | 2026-12-29 | Regular rates; implicit caching only. [ID and unified context](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon). [Cache-write change on 2027-01-12](https://ai.google.dev/gemini-api/docs/caching#gemini-4-caching-pricing-changes). |
| `gemini-helium` | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) | Google Gemini API | global USD | 2026-12-29 | Regular rates; implicit caching only. [ID and unified context](https://ai.google.dev/gemini-api/docs/models/gemini-helium). [Cache-write change on 2027-01-12](https://ai.google.dev/gemini-api/docs/caching#gemini-4-caching-pricing-changes). |
| `kimi-k3.2-flash` | [Pricing HTML](https://platform.kimi.ai/docs/pricing/chat) | Kimi API | global / international USD | 2026-12-29 | First-party global pre-tax USD; absent from the [Batch table](https://platform.kimi.ai/docs/pricing/batch). [Quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart). |
| `glm-5.4` | [Pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI | international API | 2026-12-29 | Regular USD list prices. [ID and context](https://docs.z.ai/guides/llm/glm-5.4). |
| `mistral-5-flash` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Public preview. [ID and context](https://docs.mistral.ai/models/mistral-5-flash). |
| `mistral-5-nano` | [Pricing](https://docs.mistral.ai/inference/pricing) | mistral | global | 2026-12-29 | Public preview. [ID and context](https://docs.mistral.ai/models/mistral-5-nano). |
| `qwen4-max` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | global / Frankfurt | 2026-12-29 | Global USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen4-max). [Cache documentation](https://www.alibabacloud.com/help/en/model-studio/context-cache) defers rates to the console. |
| `qwen4-35b-a3b` | [Pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Alibaba Cloud Model Studio | global / Frankfurt | 2026-12-29 | Global USD; both thinking modes. [Model page](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) publishes the cache rates. |
| `muse-glimmer-1.5-30b` | [Pricing](https://api.deepinfra.com/models/list) | DeepInfra | public serverless / region unspecified | 2026-12-29 | USD serverless list rates; cents_per_token multiplied by 10,000. Cache factor from model metadata. |

## Model identity and availability

OpenAI context and IDs: [model catalog](https://developers.openai.com/api/docs/models); model-specific pages linked below. GPT-5.5 Pro Batch/Flex long-context cells are unavailable and those services stop at 272,000 input tokens. Batch/Flex/Fast/Ultrafast rates are transcribed independently from the complete [pricing markdown](https://developers.openai.com/api/docs/pricing.md). Fast replaces the former Priority name. [Ultrafast availability](https://developers.openai.com/api/docs/guides/ultrafast-mode): Sol supports global processing and US/EU residency; Astra supports global processing and US residency only. Regional/FedRAMP uplifts are excluded. GPT-5.6 Sol has a promotional label without a separately published undiscounted rate; its published table rates are used and that exception is noted.

Claude IDs, context and active status: [models](https://platform.claude.com/docs/en/models/overview), [deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations). Batch/cache multipliers and Opus Fast rates are documented on the pricing page. Primary Anthropic IDs use the exact documented Claude API IDs, including the dated Haiku snapshot. Generic opus, sonnet, haiku and fable aliases follow the current models; version aliases and former dotted catalog IDs remain attached to their versions. See the [catalog naming convention](../README.md#match-a-model-name).

DeepSeek [pricing and redirects](https://api-docs.deepseek.com/quick_start/pricing/) identifies `deepseek-flash` as V4.1 Flash, including the former V4 Flash Vision endpoint. V4 Pro serves V4-Pro-0813. Peak rates are the baseline; off-peak is 50% cheaper.

Qwen IDs/context: the pricing bands on [Model Studio pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing). Global Frankfurt prices are used when available, otherwise Singapore international. [Cache documentation](https://www.alibabacloud.com/help/en/model-studio/context-cache) defers some new-model rates to the console, so those previous cache rates were removed. Qwen 27B and 3.7 Flash use the documented 20% implicit cache factor. Batch for Qwen 3.7 Flash is offered only in [Beijing](https://www.alibabacloud.com/help/en/model-studio/batch-inference), so the Global row has no Batch tier. Explicit caching differs and is excluded.

Z.AI IDs/context: [GLM-5.3](https://docs.z.ai/guides/llm/glm-5.3), [Flash/FlashX](https://docs.z.ai/guides/vlm/glm-5.3-flash), [GLM-5.2](https://docs.z.ai/guides/llm/glm-5.2), [GLM-4.7/FlashX](https://docs.z.ai/guides/llm/glm-4.7). Token cache reads and temporary storage discounts are distinct.

xAI model pages have complete markdown tables at the same URLs with `.md` appended. The high band starts at exactly 200,000 prompt tokens. Grok 4.20 is served by `grok-4.20-0309-reasoning`. [Retirement guidance](https://docs.x.ai/developers/migration/may-15-retirement) redirects fast endpoints to 4.3 and the specific code endpoint to Build 0.1; the generic overview paragraph conflicts with the code-specific guidance, so the model page and code-specific guidance take precedence.

Google IDs/context: [model documentation](https://ai.google.dev/gemini-api/docs/models). Flash 3.6–3.8 use the published regular rates effective 2027-01-01, with the 2026 50% discount in notes. [Deprecations](https://ai.google.dev/gemini-api/docs/deprecations) confirms Gemini 3 Pro Preview retired on 2026-03-09. Its historical row is retained and explicitly unverified.

DeepInfra [public model metadata](https://api.deepinfra.com/models/list) supplies endpoint IDs, served context, price factors and `replaced_by` redirects. Scout is served at 327,680 tokens, rather than the weights’ advertised 10M. Llama 3.3 and 3.1 use the active Turbo endpoints. Maverick’s retired DeepInfra endpoint redirects to Gemma 4 31B Turbo; its names are aliases of that served model. Cache read factors are applied to uncached input rates. [Service pricing](https://docs.deepinfra.com/text-generation/openai-api) applies Priority +50% and Flex -20% to per-token rates. Consumers should use the returned service tier for billing because unsupported requested services can be served as standard. No cache rate is inferred when the metadata field is null.

Mistral IDs/context: [current lineup](https://docs.mistral.ai/getting-started/models) and per-model pages in the conditions column. Large 4 is public preview. Its sale discount is a note; the original rate is the baseline. Batch/Priority UI labels do not establish per-model prices in the retrieved table, so those services are omitted.

Cohere availability/context: [models](https://docs.cohere.com/docs/models). Command A+, Reasoning, Vision, Translate and North models provide free evaluation or sales/private deployment access without public paid token rates and are excluded. Deprecated `command-r` and `command-r-plus` endpoints are not aliases of the newer dated models. Aya Expanse 8B is retired; 32B remains live.

Moonshot [first-party pricing](https://platform.moonshot.ai/docs/pricing) could not be retrieved (HTTP 403). The 2026-10-08 check recovered first-party K3 and K2.7 pricing from the new platform.kimi.ai markdown URL; those rows are updated. K2.5 is absent from the current table and retains its previous date and note. The `chat-latest-07012026` snapshot cannot be established by the rolling `chat-latest` price row; it also retains its date and note. The generic name now resolves to the separately verified rolling `chat-latest` entry.

## OpenAI model references

- [gpt-5.6-luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
- [gpt-5.6-terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra)
- [gpt-5.6-sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol)
- [gpt-5.4](https://developers.openai.com/api/docs/models/gpt-5.4)
- [gpt-5.4-mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- [gpt-5.3-codex](https://developers.openai.com/api/docs/models/gpt-5.3-codex)
- [gpt-6.3-astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [gpt-6.2-astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra)
- [gpt-6.2-sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- [gpt-6.2-cyber](https://developers.openai.com/api/docs/models/gpt-6.2-cyber)
- [gpt-6-astra](https://developers.openai.com/api/docs/models/gpt-6-astra)
- [gpt-6.1-sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
- [gpt-6-sol](https://developers.openai.com/api/docs/models/gpt-6-sol)
- [gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- [gpt-5.5](https://developers.openai.com/api/docs/models/gpt-5.5)
- [gpt-5.5-pro](https://developers.openai.com/api/docs/models/gpt-5.5-pro)
- [gpt-5.4-nano](https://developers.openai.com/api/docs/models/gpt-5.4-nano)
- [gpt-5.4-pro](https://developers.openai.com/api/docs/models/gpt-5.4-pro)

## Targeted review on 2026-10-08

Anthropic's published table adds Haiku 5.5 with a 100,000-token boundary and reduces Sonnet 5.5 cache-read rates. The `haiku` alias now follows 5.5; 4.5 remains available under its version names. Haiku's 1M context and API ID are confirmed on its model page. Input/output, cache-write and cache-read rates are transcribed separately for both context bands; documented Batch/caching discounts stack.

The complete OpenAI pricing markdown is unchanged from the previous fetched snapshot. Tracked DeepInfra serving endpoints have unchanged prices, cache factors, context limits and retirement targets, even though unrelated model metadata changed. These checks do not advance every model's verification date. The DeepSeek public peak table is also unchanged. Kimi’s new platform publishes complete pricing in markdown/JSX tables: K3 is $3/$15, with $0.30 cached input and $3/$6 writes for 5min/1h TTL; K2.7 Code is $0.95/$4 with $0.19 cached input. Their exact served limits are 1,048,576 and 262,144 tokens. HTML rendering omits these table literals, so the markdown is the recorded evidence. K2.5 remains unverified. Other providers retain the previous full-refresh dates; this is a targeted check, not a claim that every provider was reverified.

## Targeted update on 2026-10-14

Added Gemini 4 Argon and the previously omitted Kimi K2.6 and K2.7 Code HighSpeed endpoints. Argon uses published regular rates with its temporary 50% discount in notes, consistent with the catalog's other Google entries. Its context limit is shared by input and output; caching is implicit only. K2.6 includes the documented Batch factor; HighSpeed remains a separate endpoint without inferred Batch or cache-write rates. GPT-6.1 Sol adds both Ultrafast context bands, including independently published cache-read and cache-write rates. Only these four rows receive the new verification date. Other rows retain their dates and prior verification gaps.

## Historical catalog

The pinned [v0.1.1 catalog](https://raw.githubusercontent.com/mlamp/token-prices/v0.1.1/prices/current.json) remains schema v1 with its original 2026-09-01/02 aggregator provenance. It is not maintained as a second moving catalog.

## Targeted update on 2026-11-05

Schema v3 adds explicit 30m/12h cache-write prices. OpenAI default cache_write remains the 30m rate; the fields are alternative prices, never additive. GPT-5.3 Codex and Chat Latest remain documented but are absent from the current pricing table; their prior price dates remain unchanged.

Kimi chat and [Batch HTML](https://platform.kimi.ai/docs/pricing/batch) contain table literals missing from the markdown. These were inspected as inert data without executing page code. K3 and K3.1 Pro include independently published Batch rates. Batch K2.6 cache hits are published as $0.10, taking precedence over the inferred $0.096. K2 endpoints are closed to new users and scheduled for retirement by end of December. K2.5 remains unverified.

Google [deprecations](https://ai.google.dev/gemini-api/docs/deprecations) confirms 3.5 Flash routes to 3.6 and 3.7 Flash routes to 3.8; their former names now resolve to the served models. Flash-Lite 3.5 Batch cache hits are $0.015; Flex remains $0.02. Mistral Large 4 now has regular $0.70/$2.10 rates and $0.07 cache reads. Large 3 and Medium 3.5 were deprecated October 31; historical rates and dates are retained. DeepSeek Flash serves the 1017 update at unchanged rates. Five tracked DeepInfra endpoints match. Earlier provenance paragraphs describe historical checks; this section supersedes their availability and rate statements.

## Targeted update on 2026-11-13

Added Fable 5.2, Mythos 5.2, GPT-6 Cyber, Gemini 4 Carbon and Hydrogen. Generic Fable aliases now resolve to 5.2; version-specific aliases and historical prices remain on 5.1, marked legacy. The generic Gemini 4 alias now resolves to Carbon.

[Opus 4.8 Fast availability](https://platform.claude.com/docs/en/build-with-claude/fast-mode) was rechecked: Fast is deprecated, requires `fast-mode-2026-02-01`, and is removed November 30. Standard remains current. Its token prices still match.

Kimi migrated its Chat and Batch tables to a Mintlify manifest. The source helper reads the compiled table literals as inert text, retaining support for the prior Next.js format. Recovered rates match all tracked Kimi rows; their November 5 price dates remain unchanged. Broader source checks do not advance unchanged rows. The general OpenAI audit omits Cyber, so its model page is the pricing authority. Existing verification gaps remain.

## Full refresh on 2026-12-29

Rows dated 2026-12-29 were compared with the provider sources in the table. Earlier sections describe historical checks; this section supersedes their price, alias and availability statements.

Added Claude Opus 5.6 and Sonnet 5.6, GPT-6.3 Astra, GPT-6.2 Astra, Sol and Cyber, Gemini Neon and Helium, Kimi K3.2 Flash, GLM-5.4, Mistral 5 Flash and Nano, Qwen4 Max and Qwen4 35B, and Muse Glimmer 1.5. Generic aliases `opus`, `sonnet`, `astra`, `sol`, `codex` and `cyber` follow the new versions; version-specific names stay with their versions.

Price changes:

- GPT-5.6 Sol returned to regular rates, $5/$30, after its $4/$20 promotion.
- GPT-6 Cyber now publishes long-context cache writes.
- Grok 4.5, 4.6 and 4.7 now have a 20% [Batch discount](https://docs.x.ai/developers/pricing) on all token types.
- Qwen 3.8 implicit cache-hit rates are published on each model page and are now listed.
- Qwen 3.7 Flash loses its Batch tier, which Alibaba offers only in Beijing.
- [Claude Opus 4.8 Fast](https://platform.claude.com/docs/en/build-with-claude/fast-mode) was removed on November 30, so its tier is gone.

GPT-6.2 Astra and Sol Ultrafast use the regular rate, 6x Standard, which OpenAI publishes as effective March 1, 2027. The current 3x rate is a promotion and is recorded in notes. This matches the treatment of Google's dated promotions. The audit helper applies the same rule. OpenAI's [background completion windows](https://developers.openai.com/api/docs/guides/background) discount Standard by 30% or 40%; the schema has no matching service, so they are notes.

Claude Opus 5.6 Fast is priced by Anthropic but [offered only on Claude Models on Google Cloud](https://platform.claude.com/docs/en/build-with-claude/fast-mode#feature-availability), not on the Claude API.

Google [deprecations](https://ai.google.dev/gemini-api/docs/deprecations) routes `gemini-4-argon` to Carbon for existing projects, `gemini-2.5-pro` to 3.8 Flash and `gemini-2.5-flash` to 3.5 Flash-Lite, each billed at the target's rates. Those names are now aliases and the separate Argon row is removed. [Gemini 4 cache writes](https://ai.google.dev/gemini-api/docs/caching#gemini-4-caching-pricing-changes) become chargeable on January 12, 2027; no write rate is listed before then.

[xAI release notes](https://docs.x.ai/developers/release-notes) record the end of life of Grok Build 0.1 on November 19. OpenAI [deprecations](https://developers.openai.com/api/docs/deprecations) schedules GPT-5.3 Codex and GPT-5.4 Nano for shutdown on April 1, 2027. Codestral 2508 [retires on December 31](https://docs.mistral.ai/models/codestral-25-08). Kimi lists [K2.5 as deprecated](https://platform.kimi.ai/docs/models). These rows are marked legacy.

Mistral's pricing table no longer lists cached rates for Small 4 and Ministral 3. Its [caching documentation](https://docs.mistral.ai/inference/conversations/advanced/prompt-caching) sets the default at 10% of input, so the existing rates stand.

Excluded: OpenAI Rosalind, Law and Healthcare configurations have specialized access or promotional terms and no published model specifications. Cohere Command A+ has conflicting public prices, $0 and $2.50/$10. DeepInfra also hosts new models from developers this catalog does not track, such as Tencent, Thinking Machines and inclusionAI. Older models that were never tracked are not added.

Not verified: `command-a-03-2025`, whose price is absent from the retrieved Cohere pages, plus retained historical or retired rows (`chat-latest-07012026`, `kimi-k2.5`, `gemini-3-pro-preview`, `grok-build-0.1`, `mistral-large-2512`, `mistral-medium-3-5`, `codestral-2508`).
