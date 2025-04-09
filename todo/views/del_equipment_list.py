from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from todo.models import Equipment, EquipmentList
from todo.utils import staff_check


@login_required
@user_passes_test(staff_check)
def del_list(request, list_id: int, list_slug: str) -> HttpResponse:
    """Delete an entire list. Only staff members should be allowed to access this view.
    """
    equipment_list = get_object_or_404(EquipmentList, id=list_id)

    # check whether current user is a member of that group AND a staffer.   
    if not request.user.is_staff:
        raise PermissionDenied

    if request.method == "POST":
        EquipmentList.objects.get(id=equipment_list.id).delete()
        messages.success(request, "{list_name} is gone.".format(list_name=equipment_list.name))
        return redirect("todo:lists")
    else:
        pass

    context = {
        "equipment_list": equipment_list,
    }

    return render(request, "todo/del_equipment_list.html", context)
