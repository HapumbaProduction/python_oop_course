class CustomLabel:
    def __init__(self, text, **kwargs):
        self.text = text
        self.config(**kwargs)

    def config(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
