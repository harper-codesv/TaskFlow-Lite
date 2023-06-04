from taskflow_lite import Flow, Task


def test_flow_stops_on_failure():
    def will_fail(context):
        raise RuntimeError("boom")

    def should_not_run(context):
        return "nope"

    flow = Flow("failing_flow")
    flow.add_step("first", Task("first", will_fail))
    flow.add_step("second", Task("second", should_not_run))

    result = flow.run()

    assert not result.success
    assert result.failed_step == "first"
    assert "second" not in result.outputs

