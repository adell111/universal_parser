class Field:
    def __init__(self, name, selector, attribute=""):
        self.name = name.strip()
        self.selector = selector.strip()
        self.attribute = attribute
    def to_dict(self):
        return {
            "name": self.name,
            "selector": self.selector,
            "attribute": self.attribute
        }
    @staticmethod
    def from_dict(data):
        return Field(data['name'], data['selector'], data['attribute'] )

