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

