from review_processor import load_reviews
import typer




def load_file_review(file_name: str) -> None:   #It's a return type hint that indicates the function is expected to return None.
    reviews = load_reviews(file_name)

    for idx, line in enumerate(reviews, start=1):
        print(f"{idx}: {line}")

    print(f"Processed reviews: {len(reviews)}")





app = typer.Typer()


@app.command()
def main(file_name: str):
    try:
        load_file_review(file_name)
    
    except FileNotFoundError:
        message = f"Error: File {file_name} was not found."
        message = typer.style(message, fg=typer.colors.WHITE, bg=typer.colors.RED)
        typer.echo(message, err=True)
        raise typer.Exit(code=1)
    
    except ValueError as exc:
        exec_msg = typer.style(exc, fg=typer.colors.WHITE, bg=typer.colors.RED)
        typer.echo(exec_msg, err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()