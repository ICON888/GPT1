"""Command-line entry point."""

import argparse

from .app import add, divide, greet, multiply, subtract


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for beginner-friendly demo commands."""
    parser = argparse.ArgumentParser(
        description="Beginner Python CLI demo",
        epilog=(
            "Examples:\n"
            "  python3 -m src.main greet Alice\n"
            "  python3 -m src.main add 1 2\n"
            "  python3 -m src.main div 8 2"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    greet_parser = subparsers.add_parser("greet", help="Print greeting")
    greet_parser.add_argument("name", help="Name to greet")

    for command_name, help_text in [
        ("add", "Add two numbers"),
        ("sub", "Subtract two numbers"),
        ("mul", "Multiply two numbers"),
        ("div", "Divide two numbers"),
    ]:
        cmd = subparsers.add_parser(command_name, help=help_text)
        cmd.add_argument("a", type=float, help="First number")
        cmd.add_argument("b", type=float, help="Second number")

    return parser


def execute_command(args: argparse.Namespace) -> str:
    """Execute parsed command and return output text."""
    if args.command == "greet":
        return greet(args.name)
    if args.command == "add":
        return str(add(args.a, args.b))
    if args.command == "sub":
        return str(subtract(args.a, args.b))
    if args.command == "mul":
        return str(multiply(args.a, args.b))
    if args.command == "div":
        return str(divide(args.a, args.b))

    raise ValueError(f"Unsupported command: {args.command}")


def main() -> None:
    """Run CLI actions."""
    parser = build_parser()
    args = parser.parse_args()

    try:
        output = execute_command(args)
    except ValueError as error:
        parser.error(str(error))
        return

    print(output)


if __name__ == "__main__":
    main()
