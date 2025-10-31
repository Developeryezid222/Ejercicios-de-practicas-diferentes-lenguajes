class ConfigurationManager:
    _instance = None

    def new (cls, *arg, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.__initialize(*arg, **kwargs)
        return cls._instance
    
    def _initialize(self, config_file):
        self.configurations = self._load_config(config_file)


    def _load_config(self, config_file):

        return {
            "database_Url:" "Localhost 1821"
            "Api Key:" "12345frpo"
            "debug_mode": True
        }
    
    def get_configurations(self, key):
        return self.configurations.get(key)
    
   