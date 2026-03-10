import os
import logging
from dotenv import load_dotenv
from agents import Agent, Runner

from tools import calculator, translator
from memory import SessionMemory

load_dotenv()

logging.basicConfig(
    filename="agent_log.txt",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


class ReasoningAssistant:
    def __init__(self):
        self.memory = SessionMemory(max_turns=6)

        self.reasoner = Agent(
            name="Reasoner",
            instructions=(
                "You are a reasoning assistant. "
                "Think through the problem step by step. "
                "Use tools when helpful. "
                "Be concise but correct."
            ),
            tools=[calculator, translator],
        )

        self.reflector = Agent(
            name="Reflector",
            instructions=(
                "You review a draft answer. "
                "Fix mistakes, improve clarity, and return only the improved final answer."
            ),
        )

    def validate(self, user_input: str) -> str | None:
        text = user_input.strip()
        if not text:
            return "Please enter a valid question."
        if len(text) < 3:
            return "Please provide a more detailed query."
        return None

    def _build_prompt(self, user_input: str) -> str:
        summary = self.memory.summary or "None"
        recent = self.memory.recent_text() or "None"

        return f"""
Conversation summary:
{summary}

Recent conversation:
{recent}

Current user query:
{user_input}

Instructions:
1. Understand the user's request.
2. Use tools if needed.
3. Give a clear draft answer.
""".strip()

    def ask(self, user_input: str) -> str:
        validation_error = self.validate(user_input)
        if validation_error:
            return validation_error

        logging.info("USER: %s", user_input)
        self.memory.add("user", user_input)

        prompt = self._build_prompt(user_input)

        draft_result = Runner.run_sync(self.reasoner, prompt)
        draft = str(draft_result.final_output).strip()

        logging.info("DRAFT: %s", draft)

        reflect_prompt = f"""
User question:
{user_input}

Draft answer:
{draft}

Please improve it if needed and return the final answer only.
""".strip()

        final_result = Runner.run_sync(self.reflector, reflect_prompt)
        final_answer = str(final_result.final_output).strip()

        logging.info("FINAL: %s", final_answer)
        self.memory.add("assistant", final_answer)

        return final_answer

    def reset(self):
        self.memory.clear()