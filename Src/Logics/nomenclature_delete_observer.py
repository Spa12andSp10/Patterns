from Src.Core.abstract_observation import abstract_observation
from Src.Core.event_type import event_types
from Src.Core.message_type import message_type
from Src.Dtos.log_event_dto import log_event_dto
from Src.Logics.observer import observer
from Src.Logics.storage_manager import storage_manager

class nomenclature_delete_observer(abstract_observation):
    """Наблюдатель, который реагирутек на удаление номенклатуры"""
    def __init__(self, storage: storage_manager = None):
        if storage is not None:
            self._storage = storage
        else:
            self._storage = storage_manager()

    def handler(self, event_type, params = None):
        event_name = getattr(event_type, "value", event_type)

        if event_name != event_types.DELETE_NOMENCLATURE.value:
            return None
        if not isinstance(params, dict):
            return None

        if params.get("_nomenclature_cleanup_done"):
            return None

        name = params.get("full_name")
        if not name:
            return None

        params["_nomenclature_cleanup_done"] = True

        cloud = []
        for i in self._storage.recipes:
            if i.remove_ingredient(name):
                i.preparation_method.pop(name, None)
                cloud.append(i.name)

        params["cleaned_recipes"] = cloud

        if len(cloud) > 0:
            reciesp = ", ".join(cloud)
            message =  f"Ингредиент с названием {name} был удаоенин из рецептов {reciesp}. Их количествао {len(cloud)}"
        else:
            message = f"Не найден ингредиент с названием {name} в рецептах"

        observer.create(event_types.DELETE_OBJECT, log_event_dto.create(message=message, system_name="nomenclature", message_type=message_type.INFO).to_dict())