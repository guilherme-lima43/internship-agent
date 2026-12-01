import asyncio
from agent_framework import AgentSession, InMemoryHistoryProvider
from agent import job_agent

async def main():
    print()
    print("╔═════════════════════════════════════════╗")
    print("║ 🤖 Internship Agent - Assistente de Carreira    ║")
    print("║ ⚡  Powered by Agent Framework + Azure   ║")
    print("║ 💡 Digite 'sair' para encerrar          ║")
    print("╚═════════════════════════════════════════╝")
    print()

    history = InMemoryHistoryProvider()
    job_agent.context_providers = [history]
    session = AgentSession()

    while True:
        user_input = input("💬 Você -> ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("sair", "exit", "quit"):
            print("Programa de agente encerrado.")
            break

        print("\nTrabalhando nisso...\n")
        try:
            response = await job_agent.run(user_input, session=session)
            print(response.text)
            print("\n" + "-" * 50 + "\n")
        
        except Exception as e:
            print(f"Erro: {e}\n")

if __name__ == "__main__":
    asyncio.run(main())