from taskflow_lite import Flow, Task


def test_flow_runs_steps_in_order():
    recorded = []

    def first(context):
        recorded.append(("first", dict(context)))
        return 1

    def second(context):
        recorded.append(("second", dict(context)))
        return context["first"] + 1

    flow = Flow("test_flow")
    flow.add_step("first", Task("first", first))
    flow.add_step("second", Task("second", second))

    result = flow.run()

    assert result.success
    assert result.outputs["first"] == 1
    assert result.outputs["second"] == 2
    assert result.steps == ["first", "second"]

