"""
TaskFlow Lite core package.

This module will expose the public API for defining tasks and flows.
"""

__all__ = ["Task", "Flow"]


class Task:
    """Placeholder for the basic task abstraction."""

    def __init__(self, name, fn):
        self.name = name
        self.fn = fn


class Flow:
    """Placeholder for the basic flow abstraction."""

    def __init__(self, name, steps=None):
        self.name = name
        self.steps = steps or []

