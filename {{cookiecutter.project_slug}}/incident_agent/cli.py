import click
from .orchestrator import Orchestrator

@click.command()
@click.argument("prompt")
def main(prompt: str):
    agent = Orchestrator()
    print(agent.run(prompt))

if __name__ == "__main__":
    main()
