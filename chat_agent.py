"""Foundry 에이전트와 터미널에서 대화합니다.

준비와 실행은 call_agent.py와 같습니다.
  python chat_agent.py
종료하려면 exit 또는 quit 입력.
"""

from call_agent import ask

if __name__ == "__main__":
    print("에이전트 채팅 시작. 종료: exit")
    while True:
        message = input("나 > ").strip()
        if message.lower() in ("exit", "quit"):
            break
        if not message:
            continue
        print("에이전트 >", ask(message))
