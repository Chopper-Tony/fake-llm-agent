from agent import LLMAgent

if __name__ == "__main__":
  agent = LLMAgent()
  reply = agent.handle("현정", "날씨는 어때?")
  print("응답:", reply)