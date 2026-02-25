from markdown import Extension
from markdown.treeprocessors import Treeprocessor
import xml.etree.ElementTree as etree
import html
import copy
import re

DEFAULT_CONFIG = {}

FIND=r"""(?P<group1>\]\(|src="|image: )(?P<group2>[a-zA-Z0-9./\-_]*(png|jpg|mp4))(?P<group4>\)|"| *\n)"""
REPLACE=r'''\g<group1>{% static '\g<group2>' %}\g<group4>'''

class FindReplaceProcessor(Treeprocessor):

    def __init__(self,find,replace,*args,**kwargs):
        self.find = find
        self.replace = replace
        super().__init__(*args,**kwargs)

    def replace_static(self,text):
        results = re.sub(self.find,self.replace,text)
        return results

    def run(self,lines):
        new_lines = []
        for line in lines:
            m = re.search(RE_STATIC, line)
            if not not m:
                newline = self.replace_static(line)
                print(line,newline)
                line= newline
            new_lines.append(line)
        return new_lines

class FindReplaceExtension(Extension):
    def __init__(self, *args, **kwargs):

        self.config = {
            'find': [FIND,'REGEX search string'],
            'replace': [REPLACE,'the replacement string']
        }

        super().__init__(*args, **kwargs)

    def extendMarkdown(self, md):
        """Add support for keys."""

        find=self.getConfig('find')
        replace=self.getConfig('replace')

        md.preprocessors.register(FindReplaceProcessor(find,replace),'static_processor',200)
        
def makeExtension(*args, **kwargs):
    return FindReplaceExtension(*args, **kwargs)