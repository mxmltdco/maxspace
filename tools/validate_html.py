import os
from html.parser import HTMLParser

class Validator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = set()
        self.duplicate_ids = []
        self.void_tags = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if 'id' in attrs_dict:
            elem_id = attrs_dict['id']
            if elem_id in self.ids:
                self.duplicate_ids.append((elem_id, self.getpos()))
            else:
                self.ids.add(elem_id)

        if tag not in self.void_tags:
            self.tags.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        if tag in self.void_tags:
            return
        if not self.tags:
            self.errors.append(f"Unexpected closing tag </{tag}> at line {self.getpos()[0]}")
            return
        last_tag, pos = self.tags.pop()
        if last_tag != tag:
            self.errors.append(f"Mismatched tag: expected </{last_tag}> (opened at {pos[0]}), found </{tag}> at line {self.getpos()[0]}")

val = Validator()
with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

val.feed(content)

print(f"Unclosed tags count: {len(val.tags)}")
for t, pos in val.tags[:20]:
    print(f"  Unclosed <{t}> opened at line {pos[0]}")

print(f"\nMismatched/Unexpected tags: {len(val.errors)}")
for err in val.errors[:20]:
    print(f"  {err}")

print(f"\nDuplicate IDs: {len(val.duplicate_ids)}")
for did, pos in val.duplicate_ids:
    print(f"  Duplicate id='{did}' at line {pos[0]}")
