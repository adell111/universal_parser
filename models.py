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

    @property
    def count(self):
        return len(self._rows)

    @property
    def is_empty(self):
        return self.count == 0       
        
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

    def _sort_key(value: str):
        try:
            num = float(value.replace(',','.'))
            return (0, num)
        except ValueError:
            return (1, value.lower())

    def sorted_by(self, column: str, reverse = False) -> ParsedTable:
        if column not in self._field_names:
            return ParsedTable(self._rows,self._field_names)
        result: list[dict] = []
        empty: list[dict] = []
        for row in self._rows:
            value = row.get(column,"")
            if value:
                result.append(row)
            else:
                empty.append(row)
        sort_rows = sorted(result, key=lambda row: self._sort_key(row.get(column, "")), reverse = reverse)
        return ParsedTable(sort_rows + empty, self._field_names)
