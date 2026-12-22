import ollama
import typer

from agent.researcher import run_research

app = typer.Typer(
    help="Autonomous Web Research Agent"
)

models_app = typer.Typer(
    help="Manage Ollama models"
)

app.add_typer(models_app, name="models")


@models_app.command("list")
def list_models():

    """List locally installed models."""

    result = ollama.list()

    for model in result.models:
        print(model.model)


@models_app.command("pull")
def pull_model(name: str):

    """Download an Ollama model."""

    print(f"Downloading {name}...")

    ollama.pull(name)

    print("Model downloaded successfully.")


@models_app.command("remove")
def remove_model(name: str):

    """Remove a local model."""

    ollama.delete(name)

    print(f"Removed {name}")


@app.command()
def research(
    url: str,
    model: str = typer.Option(
        "qwen3:8b",
        "--model",
        "-m"
    ),
    max_steps: int = typer.Option(
        8,
        "--max-steps"
    )
):

    """Research a website."""

    print(f"\nWebsite: {url}")
    print(f"Model: {model}\n")

    result = run_research(
        url=url,
        model=model,
        max_steps=max_steps
    )

    print("\nFINAL RESULT:")
    print(result)


@app.command()
def version():

    print("Web Research Agent v0.1.0")