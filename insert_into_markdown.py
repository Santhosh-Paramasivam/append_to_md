import click

@click.command
@click.option('--file', required=True, help = 'File to insert text into')
@click.option('--section', required=True, help = 'Name of markdown section to insert text into')
@click.option('--content', required=True, help = 'Content to insert into file')
def rher(file, section, content):
    '''Simple program to insert entries into a markdown file'''
    insert_text_under_heading(file, section, content)

def find_section(file, section):
    with open(file, 'r') as f:
        while True:
           line = f.readline()
           if not line:
               break
           if section in line:
               return True, f.tell()

        return False

def add_heading(file, heading_level, heading_content):
    if heading_level > 6 or heading_level < 1:
        raise ValueError("Headings can only be level 1 to 6")
    if heading_level == 1:
        insert_text(file, f'# {heading_content}')

def insert_text(file, content, byte=0):
    with open(file, 'a+') as f:
        f.seek(byte)
        f.write(f'\n- {content}\n')
        f.truncate()

def insert_text_under_heading(file, section, content):
    found = find_section(file, section)
    # print(found)
    if found:
        insert_text(file, content, found[1])

if __name__ == '__main__':
    rher()
    # output = find_section('note.md', 'special')
    # print(output)

