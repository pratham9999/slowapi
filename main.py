from typing import Any
from response import Response

class SlowAPI:
    def __init__(self)-> None:
        self.routes=dict()

    def __call__(self, environ, start_response)->Any:
        response=Response()
        for path, handler_dict in self.routes.items():
            for request_method , handler in handler_dict.items():
                if environ['REQUEST_METHOD']==request_method and path == environ['PATH_INFO']:
                    handler(environ , response)
                    start_response(response.status_code, headers=response.headers)
                    return [response.text.encode()]



    def get(self, path=None):
        def wrapper(handler):
          
            path_name=path or f"/{handler.__name__}"
            if path_name not in self.routes:
                self.routes[path_name] = {}

            self.routes[path_name]['GET'] = handler
           

        return wrapper


    


