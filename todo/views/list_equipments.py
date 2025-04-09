import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse
from django.shortcuts import render

from todo.forms import SearchForm
from todo.models import Equipment
from todo.utils import staff_check


@login_required
@user_passes_test(staff_check)
def list_equipments(request) -> HttpResponse:
    """Homepage view - list of lists a user can view, and ability to add a list.
    """

    thedate = datetime.datetime.now()
    searchform = SearchForm(auto_id=False)

    # show all equipments
    equipments = Equipment.objects.all().order_by("name")
    equipment_count = equipments.count()

    context = {
        "equipments": equipments,
        "thedate": thedate,
        "searchform": searchform,
        "equipment_count": equipment_count,
    }

    return render(request, "todo/list_equipments.html", context)
