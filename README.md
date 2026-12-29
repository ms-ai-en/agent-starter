# agent-starter

Microsoft Foundry에서 만든 에이전트를 로컬에서 호출하는 최소 코드입니다.
12/31 강의 실습 자료입니다.

## 교시별 사용 순서

| 교시 | 사용 파일 | 할 일 |
| --- | --- | --- |
| 05 다듬기 | `docs/public_cs_sample.md` | 파일 검색 도구로 에이전트에 연결 |
| 04·05 시험 | `eval/questions.jsonl` | 정상 질문과 공격 질문으로 평가 |
| 06 로컬 호출 | `.env.example`, `call_agent.py` | 엔드포인트와 에이전트 이름 복사, 1회 호출 |
| 06 채팅 | `chat_agent.py` | 터미널에서 에이전트와 대화 |
| 07 본인 에이전트 | 전체 | 본인 문서와 지시문으로 교체해 배포 |

`docs/internal_ops_sample.md`는 사내 등급 문서 예시입니다.
에이전트에 연결하지 말고, 인용하면 안 되는 문서가 무엇인지 확인하는 용도로만 씁니다.

## 실행

```bash
pip install -r requirements.txt
az login
cp .env.example .env   # PROJECT_ENDPOINT와 AGENT_NAME 채우기
python call_agent.py "위약금 계산 근거를 알려줘"
python chat_agent.py
```

인증은 비밀키가 아니라 `az login` 계정을 쓰는 `DefaultAzureCredential` 방식입니다.
`.env`에는 비밀키를 넣지 않습니다.
