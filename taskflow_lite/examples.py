from . import Flow, Task


def build_hello_flow():
    def greet(context):
        name = context.get("name", "world")
        return f"Hello, {name}!"


    def emphasize(context):
        message = context["greet"]
        return message.upper()


    greet_task = Task("greet", greet)
    emphasize_task = Task("emphasize", emphasize)

    flow = Flow("hello_flow")
    flow.add_step("greet", greet_task)
    flow.add_step("emphasize", emphasize_task)
    return flow


def run_demo():
    flow = build_hello_flow()
    result = flow.run({"name": "TaskFlow Lite"})
    return {
        "success": result.success,
        "outputs": result.outputs,
        "failed_step": result.failed_step,
    }

