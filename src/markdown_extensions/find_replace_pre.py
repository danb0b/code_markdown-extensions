from markdown import Extension
from markdown.preprocessors import Preprocessor
import re

DEFAULT_CONFIG = {}

RE_STATIC=r"""\\*\{% *static '(?P<group1>[/a-zA-Z0-9-_=.+]*)' *%\\*\}"""

class FindReplaceProcessor(Preprocessor):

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
            m = re.search(self.find, line)
            if not not m:
                newline = self.replace_static(line)
                # print(line,newline)
                line= newline
            new_lines.append(line)
        return new_lines

class FindReplaceExtension(Extension):
    def __init__(self, *args, **kwargs):

        self.config = {
            'find': [RE_STATIC,'REGEX search string'],
            'replace': [r'\g<group1>','the replacement string'],
            'priority': [200,'priority'],
            'name': [200,'name'],
        }

        super().__init__(*args, **kwargs)

    def extendMarkdown(self, md):
        """Add support for keys."""

        find=self.getConfig('find')
        replace=self.getConfig('replace')
        priority=self.getConfig('priority')
        name=self.getConfig('name')

        md.preprocessors.register(FindReplaceProcessor(find,replace),name,priority)
        
def makeExtension(*args, **kwargs):
    return FindReplaceExtension(*args, **kwargs)