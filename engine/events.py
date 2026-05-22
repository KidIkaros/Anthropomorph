# engine/events.py
"""
EventBus — Publish/Subscribe system for external inference engine.
Decoupled event routing between inference engine and application layers.
"""

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class Event:
    name: str
    payload: dict = field(default_factory=dict)
    timestamp: float = 0.0  # Set by engine clock


class EventBus:
    """Type-safe pub/sub with event-specific handlers."""

    def __init__(self):
        self._subscribers: dict[str, list[Callable]] = {}
        self._history: list[Event] = []
        self._max_history: int = 1000

    def subscribe(self, event_name: str, handler: Callable[[Event], None]):
        if event_name not in self._subscribers:
            self._subscribers[event_name] = []
        self._subscribers[event_name].append(handler)

    def unsubscribe(self, event_name: str, handler: Callable):
        if event_name in self._subscribers:
            self._subscribers[event_name] = [
                h for h in self._subscribers[event_name] if h != handler
            ]

    def publish(self, event: Event) -> None:
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history :]

        # Direct subscribers
        for handler in self._subscribers.get(event.name, []):
            handler(event)

        # Wildcard subscribers
        for handler in self._subscribers.get("*", []):
            handler(event)

    def get_history(
        self, event_name: str | None = None, limit: int = 50
    ) -> list[Event]:
        if event_name is None:
            return self._history[-limit:]
        return [e for e in self._history if e.name == event_name][-limit:]

    def has_event(self, event_name: str, within_seconds: float = 60.0) -> bool:
        return any(
            e.name == event_name
            for e in self._history
            if e.timestamp > 0
            and e.timestamp
            >= (self._history[-1].timestamp if self._history else 0) - within_seconds
        )
