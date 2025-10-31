from abc import ABC , abstractmethod


class Uibuilder(ABC):
    @abstractmethod
    def build_header(self):
        pass 

    
    @abstractmethod
    def build_Body(self):
        pass

    @abstractmethod
    def build_footer(self):
        pass

    @abstractmethod
    def get_ui(self):
        pass


    class ContcreteBuilder():

        def __init__(self):
            self.ui = {}

        def build_header(self):
            self.ui['header'] = "This is the header section"

        def build_body(self):
            self.ui['Body'] = "This is the Body section"

        def build_footer(self):
            self.ui['Footer'] = "This is the Footer section "

        
        def get_ui(self):
            return self.ui
        

class UIDirector:

    def __init__(self, builder: Uibuilder):
        self._builder = builder  

    def construc_ui(self):
        self._builder.build_header()
        self._builder.build_Body()
        self._builder.build_footer()

        return self._builder.get_ui

        
    

        