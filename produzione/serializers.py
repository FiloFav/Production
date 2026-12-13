from rest_framework import serializers
from .models import Batch, Capability, Department, Machine, Part


class DepartmentSerializer(serializers.ModelSerializer):
    machines = serializers.SerializerMethodField()

    class Meta:
        model = Department
        fields = ['id', 'name', 'machines']

    def get_machines(self, obj):
        machines_by_department = self.context.get('machines_by_department')
        if machines_by_department is not None:
            return machines_by_department.get(obj.id, [])
        return list(obj.machines.values_list('id', flat=True))
        

class PartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Part
        fields = ['id', 'code', 'description', 'weight']


class MachineSerializer(serializers.ModelSerializer):
    parts = serializers.SerializerMethodField()

    class Meta:
        model = Machine
        fields = ['id', 'department', 'serial_number', 'installation_date', 'active', 'parts']

    def get_parts(self, obj):
        parts_by_machine = self.context.get('parts_by_machine')
        if parts_by_machine is not None:
            return parts_by_machine.get(obj.id, [])
        return list(obj.parts.values_list('id', flat=True))


class CapabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Capability
        fields = ['id', 'machine', 'part', 'cycle_time_seconds']


class BatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = ['id', 'machine', 'part', 'quantity_produced', 'start', 'end']