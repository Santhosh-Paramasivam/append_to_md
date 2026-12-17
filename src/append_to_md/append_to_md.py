import click
from pathlib import Path
from datetime import datetime
import json

MD_FOLDER_PATH = Path(__file__).parent.parent.parent
CONFIG_PATH = Path.home() / "remind_in_md.json"


@click.group()
def remind_in_md():
    pass


@remind_in_md.command
@click.option("--file", required=True, help="File to insert text into")
@click.option("--content", required=True, help="Content to insert into file")
def append_to_md(file, content: str):
    """Simple program to append entries onto a markdown file"""
    insert_text(file, ("\n- " + content).encode("utf-8"), append=True)


@remind_in_md.command
def get_md_file_path():
    current_date = datetime.now().date()
    click.echo(MD_FOLDER_PATH / (str(current_date) + ".md"))
    return MD_FOLDER_PATH / (str(current_date) + ".md")


@remind_in_md.command
def load_config():
    if CONFIG_PATH.exists():
        click.echo("Exists")
    else:
        click.echo("Doesnt exist")
    with open(CONFIG_PATH, 'r') as config:
        config_values = json.loads(''.join(config.readlines()))
        click.echo(config_values)


def insert_text(file, content: bytes, byte=0, append=True):
    if append:
        with open(file, "a+") as f:
            f.write(content.decode("utf-8"))
    else:
        pass
        # with TemporaryDirectory(dir=TMP_PATH.parent) as tmp_dir:
        #     tmp_file = Path(tmp_dir) / file.replace(".md", ".tmp")
        #     with open(tmp_file, "wb") as dst, open(file, "rb") as src:
        #         dst.write(content)
        #         copyfileobj(src, dst, length=1024 * 1024)
        #
        #     tmp_file.replace(file)


if __name__ == "__main__":
    # insert_text_under_heading("note.md", "special", b"Does this still work?")
    remind_in_md()
    # append_to_md()
    # insert_text(file='note.md', content=b'Heading 1', append=False)
    # add_heading('note.md', 1, "hello")
    # output = find_section('note.md', 'special')
    # print(output)

# def find_section(file, section):
#     with open(file, "r") as f:
#         while True:
#             line = f.readline()
#             if not line:
#                 break
#             if section in line:
#                 return True, f.tell()
#
#         return False


# def add_heading(file, heading_level, heading_content):
#     if heading_level > 6 or heading_level < 1:
#         raise ValueError("Headings can only be level 1 to 6")
#     if heading_level == 1:
#         insert_text(file, f"# {heading_content}")

# def insert_text_under_heading(file: str, section: str, content: bytes):
#     found = find_section(file, section)
#     # print(found)
#     if found:
#         insert_text(
#             file,
#             content,
#             found[1],
#         )
#
