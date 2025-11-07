from rest_framework import viewsets, status
from rest_framework.response import Response
from employee_crud_app.models import Employee
from .serializers import EmployeeSerializer
from .permissions import IsAdminOrReadOnly


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    # permission_classes = [IsAdminOrReadOnly]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            "message": "New employee added successfully.",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)


    def list(self, request, *args, **kwargs):
        employees = self.get_queryset()
        serializer = self.get_serializer(employees, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        employee = self.get_object()
        serializer = self.get_serializer(employee, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            "message": "Employee details updated successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        employee = self.get_object()
        employee.delete()
        return Response({
            "message": "Employee record deleted successfully."
        }, status=status.HTTP_204_NO_CONTENT)
