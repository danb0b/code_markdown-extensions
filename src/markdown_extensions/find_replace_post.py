from markdown import Extension
from markdown.postprocessors import Postprocessor
import re

DEFAULT_CONFIG = {}

FIND=r"""(?P<group1>src=")"""
REPLACE=r'''REPLACE'''

class FindReplaceProcessor(Postprocessor):

    def __init__(self,find,replace,*args,**kwargs):
        self.find = find
        self.replace = replace
        super().__init__(*args,**kwargs)

    def replace_static(self,text):
        results = re.sub(self.find,self.replace,text)
        return results

    def run(self,text):
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            m = re.search(FIND, line)
            if not not m:
                newline = self.replace_static(line)
                # print(line,newline)
                line= newline
            new_lines.append(line)
        textout = '\n'.join(new_lines)
        # print(textout)
        return textout


class FindReplaceExtension(Extension):
    def __init__(self, *args, **kwargs):

        self.config = {
            'find': [FIND,'REGEX search string'],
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

        md.postprocessors.register(FindReplaceProcessor(find,replace),name,priority)
        
def makeExtension(*args, **kwargs):
    return FindReplaceExtension(*args, **kwargs)