"""
TaskFlow Lite core package.

This module will expose the public API for defining tasks and flows.
"""

__all__ = ["Task", "Flow", "FlowResult"]


class Task:
    """Represents a unit of work in a flow."""

    def __init__(self, name, fn):
        self.name = name
        self.fn = fn

    def run(self, context):
        return self.fn(context)


class FlowResult:
    """Holds basic information about a completed flow run."""

    def __init__(self, name, steps, outputs, failed_step=None, error=None):
        self.name = name
        self.steps = steps
        self.outputs = outputs
        self.failed_step = failed_step
        self.error = error

    @property
    def success(self):
        return self.failed_step is None


class Flow:
    """A simple linear flow of named tasks."""

    def __init__(self, name, steps=None):
        self.name = name
        self.steps = steps or []

    def add_step(self, name, task):
        self.steps.append((name, task))
        return self

    def step_names(self):
        return [name for name, _ in self.steps]

    def run(self, initial_context=None):
        context = dict(initial_context or {})
        outputs = {}
        failed_step = None
        error = None

        for step_name, task in self.steps:
            try:
                result = task.run(context)
                outputs[step_name] = result
                context[step_name] = result
            except Exception as exc:  # noqa: BLE001
                failed_step = step_name
                error = exc
                break

        return FlowResult(
            name=self.name,
            steps=[name for name, _ in self.steps],
            outputs=outputs,
            failed_step=failed_step,
            error=error,
        )
