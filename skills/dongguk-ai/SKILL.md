---
name: dongguk-ai
description: 동국 AI CHAT 서비스 API Gateway를 통해 20개 엄선 AI 모델(GPT-5, Claude, Gemini, Grok, Solar, EXAONE 등)을 호출하는 스킬. 모델 이름과 파라미터를 자동완성해주며, 채팅·이미지·비디오·음성 생성까지 모두 지원. "동국AI로", "동국 게이트웨이", "GPT-5.4로", "Claude로", "Gemini로", "그록으로", "솔라로", "소나르로", "이미지 생성", "비디오 만들어", "/dongguk" 등의 표현에서 트리거. 모델 이름이 불명확하거나 생략되면 반드시 상황별 추천 모델을 제시하고 사용자에게 선택하게 할 것.
---

# 동국 AI Gateway 스킬

동국대학교 AI CHAT 서비스 API Gateway를 통해 엄선된 20개 AI 모델에 작업을 위임하는 스킬입니다.

## 설정

**API Key**: `YOUR_DONGGUK_API_KEY`  
**Base URL**: `https://factchat-cloud.mindlogic.ai/v1/gateway`

---

## 🗺️ 상황별 모델 선택 가이드

> 모델을 명시하지 않으면 아래 표를 참고해 **가장 적합한 모델을 추천하고 확인** 후 실행한다.

| # | 상황 | 추천 모델 | 이유 |
|---|------|-----------|------|
| 1 | **범용 최고 성능** — 뭐든 제일 잘하는 것 | `gpt-5.4` | OpenAI 플래그십, 벤치마크 1위 |
| 2 | **빠른 일반 작업** — 요약·번역·Q&A | `gpt-5.4-mini` | GPT-5.4 속도↑ 비용↓ 버전 |
| 3 | **초고속·대량 처리** — 간단 분류·태깅 | `gpt-5.4-nano` | 가장 경제적, 빠른 응답 |
| 4 | **코드 생성·디버그** | `gpt-5.2-codex` | OpenAI 코드 특화 모델 |
| 5 | **깊은 분석·복잡 추론 (최고)** | `claude-opus-4-6` | Anthropic 최고 성능, 긴 문서 분석 강점 |
| 6 | **코딩·분석 균형** | `claude-sonnet-4-5` | Claude 중간 성능, 코딩/분석 균형 |
| 7 | **빠른 Claude** | `claude-haiku-4-5` | Claude 경량, 빠른 응답 |
| 8 | **멀티모달·이미지 이해** | `gemini-3.1-pro` | Google 최신 Pro, 이미지·영상 이해 |
| 9 | **빠른 Google 모델** | `gemini-3-flash` | Gemini 3 경량, 속도 우선 |
| 10 | **수학·과학·논리 추론** | `gemini-2.5-pro` | thinking_budget으로 깊은 사고 가능 |
| 11 | **추론 + 속도 균형 (Google)** | `gemini-2.5-flash` | 추론 모드이지만 빠름 |
| 12 | **최신 뉴스·시사·트렌드** | `grok-4` | xAI, 최신 정보 강점 |
| 13 | **빠른 Grok** | `grok-3-mini` | Grok 경량, 빠른 응답 |
| 14 | **실시간 웹 검색** | `sonar-pro` | Perplexity, 검색 결과 포함 답변 |
| 15 | **추론 + 실시간 검색** | `sonar-reasoning-pro` | 검색하면서 깊이 추론 |
| 16 | **한국어 최강** | `solar-pro3` | Upstage, 한국어 이해/생성 최고 |
| 17 | **한국어 대형 모델** | `k-exaone` | LG AI Research, 236B 파라미터 |
| 18 | **오픈소스·투명성 필요** | `llama-4` | Meta Llama 4, 오픈소스 계열 최강 |
| 19 | **이미지 생성** | `dall-e-4` | (image 모드) OpenAI 이미지 생성 |
| 20 | **에이전트 자동화** | `mindlogic-super-agent` | MindLogic 자체 에이전트 |

---

## 📋 파라미터 자동완성 규칙

스킬이 트리거되면 **모델 → 파라미터 → 확인** 순서로 진행한다.

### Step 1: 모델 별칭 매핑

| 사용자 입력 | 실제 model ID | 특이사항 |
|------------|-------------|---------|
| `gpt-5.4`, `GPT5.4`, `gpt5` | `gpt-5.4` | — |
| `gpt-5.4-mini`, `미니`, `mini` | `gpt-5.4-mini` | — |
| `gpt-5.4-nano`, `나노`, `nano` | `gpt-5.4-nano` | — |
| `codex`, `gpt codex` | `gpt-5.2-codex` | `/responses` 엔드포인트 |
| `claude`, `claude opus`, `오퍼스` | `claude-opus-4-6` | 최고 성능 |
| `claude sonnet`, `소네트` | `claude-sonnet-4-5-20250929` | — |
| `claude haiku`, `하이쿠` | `claude-haiku-4-5-20251001` | 빠름 |
| `gemini`, `gemini pro`, `제미나이` | `gemini-3.1-pro-preview` | thinking_level 지원 |
| `gemini flash` | `gemini-3-flash-preview` | thinking_level 지원 |
| `gemini 2.5 pro` | `gemini-2.5-pro` | thinking_budget 지원 |
| `gemini 2.5 flash` | `gemini-2.5-flash` | thinking_budget 지원 |
| `grok`, `그록` | `grok-4` | — |
| `grok mini` | `grok-3-mini` | — |
| `sonar`, `퍼플렉시티` | `sonar-pro` | 웹 검색 포함 |
| `sonar reasoning` | `sonar-reasoning-pro` | 추론+웹검색 |
| `solar`, `솔라` | `solar-pro3` | 한국어 특화 |
| `exaone`, `엑사원`, `k-exaone` | `LGAI-EXAONE/K-EXAONE-236B-A23B` | LG 한국어 |
| `llama`, `라마`, `llama-4` | `meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8` | 오픈소스 |
| `super-agent`, `슈퍼에이전트` | `mindlogic-super-agent` | MindLogic |

**모델 불명확 시** 상황을 물어보고 위 가이드 표에서 추천:
```
어떤 작업인가요? 상황에 맞는 모델을 추천해드릴게요.
① 범용 최고성능   → GPT-5.4
② 코딩·분석       → Claude Opus
③ 실시간 검색     → Sonar Pro
④ 한국어 특화     → Solar Pro3
⑤ 수학·논리 추론  → Gemini 2.5 Pro
⑥ 최신 시사 정보  → Grok 4
```

### Step 2: 작업 유형에 따른 파라미터 자동설정

| 감지 키워드 | 자동 설정 파라미터 |
|------------|----------------|
| "깊이", "추론", "복잡한", "어려운", "분석" | `reasoning_effort: "high"` (GPT) / `thinking_level: "high"` (Gemini 3.x) / `thinking_budget: 8192` (Gemini 2.5) |
| "빠르게", "간단히", "요약", "짧게" | `reasoning_effort: "low"` / `thinking_level: "minimal"` |
| "코드", "프로그래밍", "디버그", "함수" | `temperature: 0` |
| "창의적", "스토리", "소설", "아이디어" | `temperature: 1.5` |
| "JSON", "구조화", "테이블로", "파싱" | `json_mode: true` |
| "스트리밍", "실시간 출력" | `stream: true` |
| "이미지 생성", "그려줘", "그림" | `mode: image` → `/images/generate` |
| "비디오", "영상 만들어" | `mode: video` → `/video/generation` |
| "음성", "TTS", "읽어줘" | `mode: audio` → `/audio/speech` |
| "크레딧", "잔액", "남은 사용량" | `mode: credits` → `/credits` |

### Step 3: 실행 전 확인

```
📋 실행 파라미터 확인
  모델    : gpt-5.4
  프롬프트: ...
  temperature: 0.7
  reasoning_effort: high

진행할까요? (변경 원하시면 말씀해 주세요)
```

사용자가 "바로 실행", "그냥 해줘" 등으로 요청하면 확인 단계 생략.

---

## 실행 방법

`scripts/dgu_gateway.py`를 Bash 도구로 실행한다.

```bash
# 기본 채팅 (GPT-5.4)
python scripts/dgu_gateway.py --model gpt-5.4 --prompt "질문"

# 깊은 추론 (Claude Opus)
python scripts/dgu_gateway.py \
  --model claude-opus-4-6 \
  --prompt "복잡한 분석" \
  --max-tokens 16000

# Gemini 2.5 Pro 수학 추론
python scripts/dgu_gateway.py \
  --model gemini-2.5-pro \
  --prompt "미분방정식 풀어줘" \
  --thinking-budget 8192

# Gemini 3.1 Pro (thinking level)
python scripts/dgu_gateway.py \
  --model gemini-3.1-pro-preview \
  --prompt "논리 추론 문제" \
  --thinking-level high

# 실시간 웹 검색 (Sonar Pro)
python scripts/dgu_gateway.py --model sonar-pro --prompt "오늘 뉴스"

# 이미지 생성
python scripts/dgu_gateway.py --mode image --model dall-e-4 --prompt "A futuristic Seoul"

# 크레딧 조회
python scripts/dgu_gateway.py --mode credits

# 모델 전체 목록
python scripts/dgu_gateway.py --mode models
```

---

## ⚠️ 주요 제한사항

| 항목 | 내용 |
|------|------|
| temperature 고정 모델 | `gpt-5`, `gpt-5-mini` 등 일부 → 반드시 `temperature=1` |
| 추론 모델 max_tokens | 16,000 이상 권장 (미만 시 빈 응답 가능) |
| Gemini 파라미터 충돌 | `thinking_budget` ↔ `thinking_level` 동시 사용 불가 |
| Codex 엔드포인트 | `gpt-5.2-codex` → `/responses` API 사용 |
| 비디오 생성 시간 | 30~120초 소요, 폴링 간격 10초 |
| 실시간 X 데이터 | Grok은 게이트웨이 경유 시 실시간 X 데이터 없음 → Sonar Pro 사용 |
