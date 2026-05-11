# 동국 AI Chat Skill

동국대학교 AI CHAT 서비스 API Gateway를 Claude Code(Desktop)에서 바로 사용할 수 있도록 만든 **전역 스킬**입니다.

자연어로 모델 이름과 작업만 말하면, Claude가 파라미터를 자동완성해 API를 호출합니다.

---

## 지원 모델 (20개)

| 카테고리 | 모델 | 언제 쓰나 |
|----------|------|----------|
| OpenAI | GPT-5.4 | 범용 최고 성능 |
| OpenAI | GPT-5.4-mini | 빠른 일반 작업 |
| OpenAI | GPT-5.4-nano | 초고속·대량 처리 |
| OpenAI | GPT-5.2 Codex | 코드 생성·디버그 |
| Anthropic | Claude Opus 4-6 | 깊은 분석·복잡 추론 |
| Anthropic | Claude Sonnet 4-5 | 코딩·분석 균형 |
| Anthropic | Claude Haiku 4-5 | 빠른 응답 |
| Google | Gemini 3.1 Pro | 멀티모달·이미지 이해 |
| Google | Gemini 3 Flash | 빠른 Google 모델 |
| Google | Gemini 2.5 Pro | 수학·과학·논리 추론 |
| Google | Gemini 2.5 Flash | 추론 + 속도 균형 |
| xAI | Grok 4 | 최신 뉴스·시사 |
| xAI | Grok 3 Mini | 빠른 Grok |
| Perplexity | Sonar Pro | 실시간 웹 검색 |
| Perplexity | Sonar Reasoning Pro | 추론 + 실시간 검색 |
| Upstage | Solar Pro3 | 한국어 최강 |
| LG AI | K-EXAONE 236B | 한국어 대형 모델 |
| Meta | Llama 4 Maverick | 오픈소스 최강 |
| OpenAI | DALL-E 4 | 이미지 생성 |
| MindLogic | Super Agent | 에이전트 자동화 |

---

## 사용 예시

```
동국AI로 이 글 요약해줘
GPT-5.4로 코드 리뷰해줘
클로드 오퍼스로 이 문서 깊이 분석해줘
솔라로 이 문장 한국어 다듬어줘
소나르로 오늘 AI 뉴스 검색해줘
이미지 생성해줘 — 서울 야경 수채화 스타일
동국 크레딧 얼마 남았어?
```

모델을 명시하지 않으면 Claude가 상황에 맞는 모델을 추천합니다.

---

## 설치 방법

### 방법 A — 프롬프트로 자동 설치 (권장)

Claude Code 또는 Cowork 세션에서 아래 프롬프트를 입력하세요:

```
https://github.com/okdohyuk/dongguk-aichat-skill 레포를 클론해서
skills/dongguk-ai 폴더를 ~/.claude/skills/ 에 설치해줘.
API_KEY는 [내 API 키]로 교체해줘.
```

### 방법 B — 수동 설치

```bash
# 1. 레포 클론
git clone https://github.com/okdohyuk/dongguk-aichat-skill.git
cd dongguk-aichat-skill

# 2. 스킬 복사
cp -r skills/dongguk-ai ~/.claude/skills/

# 3. API 키 교체
#    skills/dongguk-ai/SKILL.md 와
#    skills/dongguk-ai/scripts/dgu_gateway.py 에서
#    YOUR_DONGGUK_API_KEY → 실제 키로 변경
```

### API 키 발급

동국대 AI CHAT 서비스 대시보드에서 발급받으세요.

---

## 구조

```
dongguk-aichat-skill/
├── README.md
└── skills/
    └── dongguk-ai/
        ├── SKILL.md              # 스킬 정의 (모델 가이드, 파라미터 자동완성)
        └── scripts/
            └── dgu_gateway.py    # API Gateway 클라이언트
```

---

## 요구사항

- [Claude Code](https://claude.ai/code) 또는 Cowork (Claude Desktop)
- Python 3.8+, `requests` 라이브러리 (`pip install requests`)
- 동국대 AI CHAT API 키

---

## 라이선스

MIT License
