from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from todo.models import Equipment

class EquipmentCreateView(CreateView):
    model = Equipment
    fields = ['name', 'location', 'equipment_number', 'description']
    template_name = 'todo/equipment_form.html'
    success_url = reverse_lazy('todo:equipments')

class EquipmentUpdateView(UpdateView):
    model = Equipment
    fields = ['name', 'location', 'equipment_number', 'description']
    template_name = 'todo/equipment_form.html'
    success_url = reverse_lazy('todo:equipments')

class EquipmentDeleteView(DeleteView):
    model = Equipment
    template_name = 'todo/equipment_confirm_delete.html'
    success_url = reverse_lazy('todo:equipments')