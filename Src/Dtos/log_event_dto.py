from Src.Core.message_type import message_type as message_type_enum
from Src.Core.validator import validator


class log_event_dto:

    def __init__(self, message: str, system_name: str,message_type: message_type_enum = message_type_enum.INFO) -> None:
        self.message = message
        self.system_name = system_name
        self.message_type = message_type

    @property
    def message(self) -> str:
        return self.__message

    @message.setter
    def message(self, value: str) -> None:
        validator.validate(value, str, "message")
        self.__message = value.strip()

    @property
    def system_name(self) -> str:
        return self.__system_name

    @system_name.setter
    def system_name(self, value: str) -> None:
        validator.validate(value, str, "system_name")
        self.__system_name = value.strip()

    @property
    def message_type(self) -> str:
        return self.__message_type

    @message_type.setter
    def message_type(self, value) -> None:
        self.__message_type = getattr(value, "value", str(value))

    @classmethod
    def create(cls, message: str,system_name: str,message_type: message_type_enum = message_type_enum.INFO) -> "log_event_dto":
        return cls(message, system_name, message_type)

    def to_dict(self) -> dict:
        return {"message": self.message, "system_name": self.system_name, "message_type": self.message_type}
