from skill.agent import BlockchainLedgerAgent


def main():
    agent = BlockchainLedgerAgent()
    print("区块链账本模型学习智能体")
    print("输入 exit 退出")

    while True:
        question = input("\n请输入问题：")
        if question.lower() == "exit":
            print("再见")
            break

        answer = agent.answer(question)
        print("\n" + answer)


if __name__ == "__main__":
    main()
