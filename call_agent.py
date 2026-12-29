"""Foundry에서 만든 에이전트를 로컬에서 한 번 호출합니다.

준비:
  pip install -r requirements.txt
  az login
  .env 파일에 PROJECT_ENDPOINT와 AGENT_NAME 입력 (.env.example 참고)

실행:
  python call_agent.py "위약금 계산 근거를 알려줘"
"""

import os
import sys

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

ENDPOINT = os.environ["PROJECT_ENDPOINT"]
AGENT_NAME = os.environ["AGENT_NAME"]


def ask(message: str) -> str:
    project = AIProjectClient(
        endpoint=ENDPOINT,
        credential=DefaultAzureCredential(),
    )
    openai_client = project.get_openai_client()
    response = openai_client.responses.create(
        input=message,
        extra_body={
            "agent_reference": {"name": AGENT_NAME, "type": "agent_reference"}
        },
    )
    return response.output_text


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "안녕하세요. 한 문장으로 자기소개 해주세요."
    print(ask(question))
