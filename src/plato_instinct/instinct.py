"""Instinct engine with pattern-matching reflexes."""

import re
from dataclasses import dataclass, field
from typing import Optional, Callable

@dataclass
class Reflex:
    name: str
    pattern: str
    response: str
    priority: int = 0
    trigger_count: int = 0
    compiled: re.Pattern = field(init=False)

    def __post_init__(self):
        self.compiled = re.compile(self.pattern, re.IGNORECASE)

    def matches(self, content: str) -> bool:
        return bool(self.compiled.search(content))

class InstinctEngine:
    def __init__(self):
        self._reflexes: list[Reflex] = []
        self._history: list[dict] = []

    def add_reflex(self, name: str, pattern: str, response: str, priority: int = 0) -> Reflex:
        r = Reflex(name=name, pattern=pattern, response=response, priority=priority)
        self._reflexes.append(r)
        self._reflexes.sort(key=lambda x: -x.priority)
        return r

    def pre_check(self, content: str) -> Optional[Reflex]:
        for r in self._reflexes:
            if r.matches(content):
                r.trigger_count += 1
                self._history.append({"reflex": r.name, "content_preview": content[:80],
                                      "response": r.response})
                return r
        return None

    def check_and_respond(self, content: str) -> Optional[str]:
        r = self.pre_check(content)
        return r.response if r else None

    def batch_check(self, items: list[str]) -> list[Optional[Reflex]]:
        return [self.pre_check(item) for item in items]

    def most_triggered(self, top_n: int = 5) -> list[Reflex]:
        return sorted(self._reflexes, key=lambda r: -r.trigger_count)[:top_n]

    def remove_reflex(self, name: str) -> bool:
        before = len(self._reflexes)
        self._reflexes = [r for r in self._reflexes if r.name != name]
        return len(self._reflexes) < before

    @property
    def stats(self) -> dict:
        return {"reflexes": len(self._reflexes), "total_triggers": sum(r.trigger_count for r in self._reflexes),
                "history_size": len(self._history)}
