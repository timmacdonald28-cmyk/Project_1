from typing import List, Dict, Optional


class SessionMemory:
    def __init__(self, max_turns: int = 6):
        self.max_turns = max_turns
        self.history: List[Dict[str, str]] = []
        self.summary: Optional[str] = None

    def add(self, role: str, content: str):
        self.history.append({"role": role, "content": content})
        self._trim()

    def _trim(self):
        max_msgs = self.max_turns * 2
        if len(self.history) > max_msgs:
            overflow = self.history[:-max_msgs]
            self.history = self.history[-max_msgs:]
            overflow_text = "\n".join(
                [f"{m['role'].upper()}: {m['content']}" for m in overflow]
            )
            if self.summary:
                self.summary += "\n" + overflow_text
            else:
                self.summary = overflow_text

    def recent_text(self) -> str:
        return "\n".join(
            [f"{m['role'].upper()}: {m['content']}" for m in self.history]
        )

    def clear(self):
        self.history = []
        self.summary = None