from django.shortcuts import render
from rest_framework import permissions, viewsets
from .models import Department, Part, Machine, Capability, Batch
from .serializers import (
    DepartmentSerializer, PartSerializer, MachineSerializer,
    CapabilitySerializer, BatchSerializer
)
from rest_framework.response import Response
from rest_framework.decorators import action
from collections import defaultdict

#modello base da cui gli altri ereditano per le permission
class PermissionedModelViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

# Create your views here.
class DepartmentViewSet(PermissionedModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        if self.action == 'list':
            machines_by_department = defaultdict(list)
            for department_id, machine_id in Machine.objects.values_list('department_id', 'id'):
                machines_by_department[department_id].append(machine_id)
            context['machines_by_department'] = machines_by_department
        return context

class MachineViewSet(PermissionedModelViewSet):
    queryset = Machine.objects.all()
    serializer_class = MachineSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        if self.action == 'list':
            parts_by_machine = defaultdict(list)
            for machine_id, part_id in Capability.objects.values_list('machine_id', 'part_id'):
                parts_by_machine[machine_id].append(part_id)
            context['parts_by_machine'] = parts_by_machine
        return context

    @action(detail=True, methods=["get"])
    def parts(self, request, pk=None):
        machine = self.get_object()
        parts = machine.parts.values("id", "description")
        return Response(list(parts))

class PartViewSet(PermissionedModelViewSet):
    queryset = Part.objects.all()
    serializer_class = PartSerializer

class BatchViewSet(PermissionedModelViewSet):
    queryset = Batch.objects.all()
    serializer_class = BatchSerializer

class CapabilityViewSet(PermissionedModelViewSet):
    queryset = Capability.objects.all()
    serializer_class = CapabilitySerializer
