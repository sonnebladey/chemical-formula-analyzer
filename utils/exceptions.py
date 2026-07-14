class UnknownElementError(Exception):

    def __init__(self,element):
        self.elements = element
        
        super().__init__(f"Unknown element: {element}")
        
class InvalidFormulaError(Exception):
    def __init__(self,message):
        super().__init__(message)
        