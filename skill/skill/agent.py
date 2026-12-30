from .prompts import (
    SYSTEM_PROMPT,
    UTXO_EXPLANATION,
    ACCOUNT_EXPLANATION,
    COMPARISON_TABLE,
)


class BlockchainLedgerAgent:
    def __init__(self):
        self.system_prompt = SYSTEM_PROMPT
        self.history = []

    def answer(self, question: str) -> str:
        q = question.lower()

        if "utxo" in q or "比特币" in q:
            result = UTXO_EXPLANATION
        elif "账户" in q or "以太坊" in q:
            result = ACCOUNT_EXPLANATION
        elif "对比" in q or "区别" in q:
            result = COMPARISON_TABLE
        else:
            result = "可以问我：什么是 UTXO？以太坊账户模型是什么？两者有什么区别？"

        self.history.append({"question": question, "answer": result})
        return result
