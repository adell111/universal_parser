class Field:
    def __init__(self, name, selector, attribute=""):
        self.name = (name or "").strip()
        self.selector = (selector or "").strip()
        self.attribute = (attribute or "").strip()

    def to_dict(self):
        return {
            "name": self.name,
            "selector": self.selector,
            "attribute": self.attribute
        }
    @staticmethod
    def from_dict(data: dict):
        return Field(data.get("name",""), data.get("selector",""),data.get("attribute","") )

class ParsedTable:
    def __init__(self, rows = None, field_names = None):
        self._rows = rows or []
        self._field_names = field_names or []
        self.count = len(self._rows)
        self.is_empty = self.count == 0
        
    def find(self,text):
        result = []
        text = str(text)
        search = text.lower().strip()
        if not search:
            return []
        for row in self._rows:
            for name in self._field_names:
                value = str(row.get(name,"")).lower()
                if search in value:
                    result.append(row)
                    break
        return result
    
