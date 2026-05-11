#!/usr/bin/env python3
"""
동국 AI CHAT 서비스 API Gateway 클라이언트
usage: python dgu_gateway.py --model gpt-5.4 --prompt "안녕" [options]
"""

import argparse
import json
import sys
import os
import time

try:
    import requests
except ImportError:
    os.system("pip install requests --break-system-packages -q")
    import requests

# ─── 설정 ───────────────────────────────────────────────
API_KEY  = "YOUR_DONGGUK_API_KEY"
BASE_URL = "https://factchat-cloud.mindlogic.ai/v1/gateway"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

# ─── 모델 별칭 → 실제 ID 매핑 (엄선 20개) ─────────────
# 번호는 SKILL.md 가이드 표와 일치
MODEL_ALIASES = {
    # ① GPT-5.4 — 범용 최고 성능
    "gpt-5.4": "gpt-5.4", "gpt5.4": "gpt-5.4", "gpt5": "gpt-5.4",
    # ② GPT-5.4-mini — 빠른 일반 작업
    "gpt-5.4-mini": "gpt-5.4-mini", "mini": "gpt-5.4-mini",
    # ③ GPT-5.4-nano — 초고속·대량 처리
    "gpt-5.4-nano": "gpt-5.4-nano", "nano": "gpt-5.4-nano",
    # ④ GPT-5.2-codex — 코드 특화 (Responses API)
    "gpt-5.2-codex": "gpt-5.2-codex", "codex": "gpt-5.2-codex",
    # ⑤ Claude Opus 4-6 — 깊은 분석·복잡 추론 최고
    "claude-opus-4-6": "claude-opus-4-6",
    "claude": "claude-opus-4-6", "claude-opus": "claude-opus-4-6",
    "opus": "claude-opus-4-6", "오퍼스": "claude-opus-4-6",
    # ⑥ Claude Sonnet 4-5 — 코딩·분석 균형
    "claude-sonnet-4-5-20250929": "claude-sonnet-4-5-20250929",
    "claude-sonnet": "claude-sonnet-4-5-20250929",
    "sonnet": "claude-sonnet-4-5-20250929", "소네트": "claude-sonnet-4-5-20250929",
    # ⑦ Claude Haiku 4-5 — 빠른 Claude
    "claude-haiku-4-5-20251001": "claude-haiku-4-5-20251001",
    "claude-haiku": "claude-haiku-4-5-20251001",
    "haiku": "claude-haiku-4-5-20251001", "하이쿠": "claude-haiku-4-5-20251001",
    # ⑧ Gemini 3.1 Pro — 멀티모달·이미지 이해
    "gemini-3.1-pro-preview": "gemini-3.1-pro-preview",
    "gemini": "gemini-3.1-pro-preview", "gemini-pro": "gemini-3.1-pro-preview",
    "제미나이": "gemini-3.1-pro-preview",
    # ⑨ Gemini 3 Flash — 빠른 Google
    "gemini-3-flash-preview": "gemini-3-flash-preview",
    "gemini-flash": "gemini-3-flash-preview",
    # ⑩ Gemini 2.5 Pro — 수학·과학·논리 추론 (thinking_budget)
    "gemini-2.5-pro": "gemini-2.5-pro",
    # ⑪ Gemini 2.5 Flash — 추론+속도 균형 (thinking_budget)
    "gemini-2.5-flash": "gemini-2.5-flash",
    # ⑫ Grok 4 — 최신 뉴스·시사
    "grok-4": "grok-4", "grok": "grok-4", "그록": "grok-4",
    # ⑬ Grok 3 Mini — 빠른 Grok
    "grok-3-mini": "grok-3-mini", "grok-mini": "grok-3-mini",
    # ⑭ Sonar Pro — 실시간 웹 검색
    "sonar-pro": "sonar-pro", "sonar": "sonar-pro", "퍼플렉시티": "sonar-pro",
    # ⑮ Sonar Reasoning Pro — 추론+실시간 검색
    "sonar-reasoning-pro": "sonar-reasoning-pro", "sonar-reasoning": "sonar-reasoning-pro",
    # ⑯ Solar Pro3 — 한국어 최강 (Upstage)
    "solar-pro3": "solar-pro3", "solar": "solar-pro3",
    "solar-pro": "solar-pro3", "솔라": "solar-pro3",
    # ⑰ K-EXAONE 236B — 한국어 대형 모델 (LG)
    "LGAI-EXAONE/K-EXAONE-236B-A23B": "LGAI-EXAONE/K-EXAONE-236B-A23B",
    "exaone": "LGAI-EXAONE/K-EXAONE-236B-A23B",
    "k-exaone": "LGAI-EXAONE/K-EXAONE-236B-A23B", "엑사원": "LGAI-EXAONE/K-EXAONE-236B-A23B",
    # ⑱ Llama 4 Maverick — 오픈소스 최강 (Meta)
    "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8": "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
    "llama": "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
    "llama-4": "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8", "라마": "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
    # ⑲ DALL-E 4 — 이미지 생성 (image 모드 전용)
    "dall-e-4": "dall-e-4", "dalle": "dall-e-4", "달리": "dall-e-4",
    # ⑳ MindLogic Super Agent — 에이전트 자동화
    "mindlogic-super-agent": "mindlogic-super-agent",
    "super-agent": "mindlogic-super-agent", "슈퍼에이전트": "mindlogic-super-agent",
}

# temperature=1 고정 모델 (다른 값이면 400)
FIXED_TEMP_MODELS = {"gpt-5", "gpt-5-mini", "gpt-5.1-chat-latest", "gpt-5.2-chat-latest"}

# Responses API가 필요한 모델
RESPONSES_API_MODELS = {"gpt-5.1-codex-max", "gpt-5.2-codex", "gpt-5.3-codex"}

# thinking_budget 지원 모델 (Gemini 2.5)
THINKING_BUDGET_MODELS = {"gemini-2.5-pro", "gemini-2.5-flash"}

# thinking_level 지원 모델 (Gemini 3.x)
THINKING_LEVEL_MODELS = {"gemini-3-flash-preview", "gemini-3.1-pro-preview", "gemini-3.1-flash-lite"}


def resolve_model(name: str) -> str:
    """별칭 또는 부분 이름을 실제 model ID로 변환."""
    # 1) 대소문자 무시 정확 매칭
    key = name.strip()
    if key in MODEL_ALIASES:
        return MODEL_ALIASES[key]
    key_lower = key.lower()
    if key_lower in MODEL_ALIASES:
        return MODEL_ALIASES[key_lower]
    # 2) 부분 매칭 (짧은 별칭→긴 이름 방향만 허용해 오매핑 방지)
    for alias, model_id in MODEL_ALIASES.items():
        if key_lower == alias:
            return model_id
        if key_lower in alias.split("-"):   # 단어 단위 매칭
            return model_id
    # 3) 매핑 없으면 원본 반환 (이미 정식 ID일 가능성)
    return name


def get_endpoint(model_id: str, mode: str) -> str:
    """모델과 모드에 맞는 엔드포인트 반환."""
    if mode == "image":
        return f"{BASE_URL}/images/generate/"
    if mode == "video":
        return f"{BASE_URL}/video/generation/"
    if mode == "audio":
        return f"{BASE_URL}/audio/speech/"
    if mode == "credits":
        return f"{BASE_URL}/credits/"
    if mode == "models":
        return f"{BASE_URL}/models/"
    if model_id in RESPONSES_API_MODELS:
        return f"{BASE_URL}/responses/"
    return f"{BASE_URL}/chat/completions/"


def list_models():
    """사용 가능한 모델 목록 조회."""
    resp = requests.get(f"{BASE_URL}/models/", headers=HEADERS, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    models = data.get("data", [])
    print(f"\n총 {len(models)}개 모델 사용 가능:\n")
    by_owner = {}
    for m in models:
        owner = m.get("owned_by", "기타")
        by_owner.setdefault(owner, []).append(m["id"])
    for owner, ids in sorted(by_owner.items()):
        print(f"  [{owner}]")
        for mid in sorted(ids):
            print(f"    • {mid}")
    return data


def get_credits():
    """크레딧 잔액 조회."""
    resp = requests.get(f"{BASE_URL}/credits/", headers=HEADERS, timeout=15)
    resp.raise_for_status()
    b = resp.json()
    m = b.get("monthly_allocated", {})
    p = b.get("purchased", {})
    t = b.get("total", {})
    print("\n💳 크레딧 현황")
    print(f"  월별 할당   : {m.get('used',0):,.1f} / {m.get('quota',0):,.0f} 사용  (남은: {m.get('remaining',0):,.1f})")
    if m.get("renewal_date"):
        print(f"  갱신일      : {m['renewal_date']}")
    print(f"  충전 크레딧 : 남은 {p.get('remaining',0):,.1f}")
    print(f"  ─────────────────────────────────")
    print(f"  전체 남은   : {t.get('remaining',0):,.1f} / {t.get('quota',0):,.0f}")
    return b


def chat(model_id: str, prompt: str, system: str = None, **kwargs):
    """채팅 완성 호출."""
    endpoint = get_endpoint(model_id, "chat")
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    body = {"model": model_id, "messages": messages}

    # temperature 처리
    temp = kwargs.get("temperature")
    if model_id in FIXED_TEMP_MODELS:
        body["temperature"] = 1  # 고정 모델
    elif temp is not None:
        body["temperature"] = temp

    # max_tokens
    if kwargs.get("max_tokens"):
        body["max_tokens"] = kwargs["max_tokens"]

    # reasoning_effort (OpenAI o시리즈, GPT-5+)
    if kwargs.get("reasoning_effort"):
        body["reasoning_effort"] = kwargs["reasoning_effort"]

    # thinking_budget (Gemini 2.5)
    if kwargs.get("thinking_budget") is not None and model_id in THINKING_BUDGET_MODELS:
        body["thinking_budget"] = kwargs["thinking_budget"]

    # thinking_level (Gemini 3.x)
    if kwargs.get("thinking_level") and model_id in THINKING_LEVEL_MODELS:
        body["thinking_level"] = kwargs["thinking_level"]

    # response_format
    if kwargs.get("json_mode"):
        body["response_format"] = {"type": "json_object"}

    # stream
    stream = kwargs.get("stream", False)
    body["stream"] = stream

    # ─ 실행 파라미터 출력 ─
    print(f"\n📋 실행 파라미터")
    print(f"  모델      : {model_id}")
    print(f"  엔드포인트: {endpoint}")
    for k, v in body.items():
        if k not in ("model", "messages", "stream"):
            print(f"  {k:<12}: {v}")
    print(f"  stream    : {stream}")
    print(f"  프롬프트  : {prompt[:80]}{'...' if len(prompt)>80 else ''}\n")

    resp = requests.post(endpoint, headers=HEADERS, json=body, stream=stream, timeout=120)
    resp.raise_for_status()

    if stream:
        print("🔄 스트리밍 응답:\n" + "─"*50)
        full = ""
        for line in resp.iter_lines():
            if not line:
                continue
            line = line.decode("utf-8")
            if line.startswith("data: "):
                data = line[6:]
                if data == "[DONE]":
                    break
                try:
                    chunk = json.loads(data)
                    delta = chunk["choices"][0]["delta"].get("content", "")
                    print(delta, end="", flush=True)
                    full += delta
                except Exception:
                    pass
        print("\n" + "─"*50)
        return {"content": full}
    else:
        result = resp.json()
        content = result["choices"][0]["message"]["content"]
        usage = result.get("usage", {})
        print("✅ 응답:\n" + "─"*50)
        print(content)
        print("─"*50)
        if usage:
            print(f"📊 토큰: 입력 {usage.get('prompt_tokens',0):,} / 출력 {usage.get('completion_tokens',0):,} / 합계 {usage.get('total_tokens',0):,}")

        # JSON 결과 출력
        print("\n[JSON OUTPUT]")
        print(json.dumps({"model": model_id, "content": content, "usage": usage}, ensure_ascii=False, indent=2))
        return result


def generate_image(prompt: str, model: str = "dall-e-4", size: str = "1024x1024", **kwargs):
    """이미지 생성."""
    endpoint = f"{BASE_URL}/images/generate/"
    body = {"model": model, "prompt": prompt, "size": size}
    print(f"\n🎨 이미지 생성 중... (모델: {model})")
    resp = requests.post(endpoint, headers=HEADERS, json=body, timeout=120)
    resp.raise_for_status()
    result = resp.json()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def generate_video(prompt: str, model: str = "veo-3.1-fast-generate-preview", **kwargs):
    """비디오 생성 (비동기 3단계)."""
    endpoint = f"{BASE_URL}/video/generation/"

    # 1단계: 시작
    print(f"\n🎬 비디오 생성 시작... (모델: {model})")
    resp = requests.post(endpoint, headers=HEADERS,
                         json={"model": model, "prompt": prompt}, timeout=60)
    resp.raise_for_status()
    op = resp.json()
    operation_id = op["operation_id"]
    print(f"  operation_id: {operation_id}")

    # 2단계: 폴링
    print("⏳ 완료 대기 중 (10초 간격)...")
    elapsed = 0
    while elapsed < 300:
        time.sleep(10)
        elapsed += 10
        status_resp = requests.get(
            f"{BASE_URL}/video/generation/{operation_id}/",
            headers=HEADERS,
            params={"model": model},
            timeout=30,
        )
        status_resp.raise_for_status()
        status = status_resp.json()
        state = status.get("status", "processing")
        print(f"  [{elapsed}s] 상태: {state}")
        if state == "completed":
            print(f"\n✅ 완료! 다운로드 URL:\n  {status.get('video_uri')}")
            print(json.dumps(status, ensure_ascii=False, indent=2))
            return status
        if state == "failed":
            print(f"\n❌ 생성 실패: {status}")
            return status

    print("\n⚠️ 타임아웃 (300초 초과)")
    return {"status": "timeout", "operation_id": operation_id}


def main():
    parser = argparse.ArgumentParser(description="동국 AI Gateway 클라이언트")
    parser.add_argument("--mode", default="chat",
                        choices=["chat", "image", "video", "audio", "credits", "models"],
                        help="실행 모드")
    parser.add_argument("--model", "-m", default="gpt-5.4",
                        help="모델 이름 또는 별칭 (기본: gpt-5.4)")
    parser.add_argument("--prompt", "-p", default="",
                        help="프롬프트 (채팅/이미지/비디오)")
    parser.add_argument("--system", "-s", default=None,
                        help="시스템 메시지")
    parser.add_argument("--temperature", "-t", type=float, default=None,
                        help="온도 0~2 (기본: 모델 기본값)")
    parser.add_argument("--max-tokens", type=int, default=None,
                        help="최대 출력 토큰 (추론 모델은 16000 이상 권장)")
    parser.add_argument("--reasoning-effort",
                        choices=["low", "medium", "high"], default=None,
                        help="추론 강도 (GPT-5+, o시리즈)")
    parser.add_argument("--thinking-budget", type=int, default=None,
                        help="사고 토큰 수 0~8192/-1 (Gemini 2.5 전용)")
    parser.add_argument("--thinking-level",
                        choices=["minimal", "low", "medium", "high"], default=None,
                        help="사고 수준 (Gemini 3.x 전용)")
    parser.add_argument("--stream", action="store_true",
                        help="SSE 스트리밍 활성화")
    parser.add_argument("--json-mode", action="store_true",
                        help="JSON 출력 모드")
    parser.add_argument("--size", default="1024x1024",
                        help="이미지 크기 (기본: 1024x1024)")
    args = parser.parse_args()

    if args.mode == "models":
        list_models()
        return

    if args.mode == "credits":
        get_credits()
        return

    # 모델 별칭 해석
    model_id = resolve_model(args.model)
    if model_id != args.model:
        print(f"ℹ️  모델 별칭 해석: '{args.model}' → '{model_id}'")

    if args.mode == "image":
        generate_image(args.prompt, model=model_id, size=args.size)
        return

    if args.mode == "video":
        generate_video(args.prompt, model=model_id)
        return

    if not args.prompt:
        print("❌ --prompt 옵션이 필요합니다.", file=sys.stderr)
        sys.exit(1)

    chat(
        model_id=model_id,
        prompt=args.prompt,
        system=args.system,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
        reasoning_effort=args.reasoning_effort,
        thinking_budget=args.thinking_budget,
        thinking_level=args.thinking_level,
        stream=args.stream,
        json_mode=args.json_mode,
    )


if __name__ == "__main__":
    main()
