class Response:
    def __init__(self, status_code: int, text)->None:
        self.status_code = status_code
        self.text = text
        self.headers=[]

    def send(self , text , status_code):
        

        