import click
from pathlib import Path
from datetime import datetime
import json

# MD_FOLDER_PATH = Path(__file__).parent.parent.parent
CONFIG_PATH = Path.home() / ".config" / "append_to_md.json"

def get_md_file_path(md_folder_path):
    current_date = datetime.now().date()
    return md_folder_path / (str(current_date) + ".md")


def load_config():
    if not CONFIG_PATH.exists():
        click.echo(f"Config does not exist at {CONFIG_PATH}")
        return None
    with open(CONFIG_PATH, "r") as config:
        config_values = json.loads("".join(config.readlines()))
        md_folder_path = Path(config_values["md_folder_path"])
        return md_folder_path

@click.command
@click.argument('message', help="The message to be appended", nargs = 1)
def append_to_md(message):
    '''Program to append messages to a markdown file'''
    md_folder_path = load_config()
    if not md_folder_path:
        click.echo("Exiting...")
        return
    md_file_path = get_md_file_path(md_folder_path)
    insert_text(md_file_path, f"\n- {message}")
    click.echo(f"Sucessfully appended to {md_file_path}")

def insert_text(file:Path, content: str):
    with open(file, "a+") as f:
        f.write(content)

if __name__ == "__main__":
    append_to_md()

