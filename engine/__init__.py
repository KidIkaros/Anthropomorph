# engine/__init__.py
"""
Anthropomorph Engine — EventBus for external inference engine.

Exports:
    Event: Dataclass for pub/sub events
    EventBus: Publish/subscribe system for decoupled event routing
"""

from engine.events import Event, EventBus

__all__ = ["Event", "EventBus"]
