from todo.views.add_list import add_list  # noqa: F401
from todo.views.del_list import del_list  # noqa: F401
from todo.views.delete_task import delete_task  # noqa: F401
from todo.views.external_add import external_add  # noqa: F401
from todo.views.import_csv import import_csv  # noqa: F401
from todo.views.list_detail import list_detail  # noqa: F401
from todo.views.list_lists import list_lists  # noqa: F401
from todo.views.remove_attachment import remove_attachment  # noqa: F401
from todo.views.reorder_tasks import reorder_tasks  # noqa: F401
from todo.views.search import search  # noqa: F401
from todo.views.task_detail import task_detail  # noqa: F401
from todo.views.toggle_done import toggle_done  # noqa: F401
from todo.views.import_equipment_csv import import_equipment_csv
from todo.views.list_equipments import list_equipments
from todo.views.equipment import EquipmentCreateView, EquipmentDeleteView, EquipmentUpdateView
from todo.views.task_parts import inventree_part_search, get_inventree_token, add_task_part, delete_task_part, get_task_parts, get_stock_id, issue_task_parts, get_task_parts_history
