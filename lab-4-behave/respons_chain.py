from abc import ABC, abstractmethod
from enum import Enum
 
class RequestType(Enum):
    SUPPLIES=1
    REPAIR=2
    COMBAT=3
 
class Request:
    def __init__(self, req_type):
        self.req_type = req_type
 
class Handler(ABC):
    def __init__(self):
        self.next_handler = None
    def set_next(self, handler):
        self.next_handler = handler
        return handler
    def pass_to_next(self, request):
        if self.next_handler:
            self.next_handler.handle(request)
        else:
            print("Запрос остался без обработки")
 
    @abstractmethod
    def handle(self, request):
        pass
 
 
class SupplyHandler(Handler):
    def handle(self, request):
        if request.req_type == RequestType.SUPPLIES:
            print("Кладовщик подготовил припасы")
        else:
            self.pass_to_next(request)
 
class RepairHandler(Handler):
    def handle(self, request):
        if request.req_type ==  RequestType.REPAIR:
            print("Корабельный мастер приступил к ремонту")
        else:
            self.pass_to_next(request)
 
class CombatHandler(Handler):
    def handle(self, request):
        if request.req_type == RequestType.COMBAT:
            print("Боевой офицер готвит команду к сражению")
        else:
            self.pass_to_next(request)