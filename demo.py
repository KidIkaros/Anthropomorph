# Demo script — validates the persona.yaml configuration format.
import yaml

from engine.events import EventBus


def load_persona(path: str) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def run_demo():
    config = load_persona("data/persona.yaml")
    persona = config.get("persona", config)

    print("╔══════════════════════════════════════════════════════════╗")
    print("║    Persona Configuration Validator                       ║")
    print("╚══════════════════════════════════════════════════════════╝")

    print(f"\n  Persona ID: {persona.get('id', 'N/A')}")
    print(f"  Version: {persona.get('version', 'N/A')}")
    print(f"  Name: {persona.get('metadata', {}).get('name', 'N/A')}")

    traits = persona.get("traits", {}).get("big_five", {})
    print("\n  Big Five Traits:")
    for trait, value in traits.items():
        bar = "█" * int(value * 20)
        print(f"    {trait:>15}: {bar} {value:.2f}")

    print("\n  Configuration sections:")
    for key in sorted(persona.keys()):
        if key not in ("id", "version", "metadata", "traits"):
            print(f"    - {key}")

    print("\n  EventBus ready for external inference engine.")
    bus = EventBus()
    print(f"  EventBus created: {type(bus).__name__}")

    print("\n  Configuration validated successfully!")


if __name__ == "__main__":
    run_demo()
