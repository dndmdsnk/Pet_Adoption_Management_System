from data.session import DBSessionManager
from data.models.log import Log

class LogService:
    def write(self, actor: str, action: str):
        with DBSessionManager() as db:
            db.add(Log(actor=actor, action=action))
