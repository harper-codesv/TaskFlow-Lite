import argparse

from .examples import build_hello_flow


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run simple TaskFlow Lite demos.")
    parser.add_argument(
        "--name",
        help="Name to greet in the hello flow.",
        default="world",
    )
    args = parser.parse_args(argv)

    flow = build_hello_flow()
    result = flow.run({"name": args.name})

    if not result.success:
        print(f"Flow failed at step: {result.failed_step}")
        if result.error is not None:
            print(f"Error: {result.error}")
        return 1

    for step_name in result.steps:
        print(f"{step_name}: {result.outputs[step_name]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

