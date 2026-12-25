from django.db.models import Q
from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import (
    Customer,
    Department,
    Employee,
    Position,
    Project,
    ProjectContract,
    Task,
    TaskAssignment,
)
from .permissions import (
    ReadOnlyOrAdminPermission,
    TaskAssignmentPermission,
    is_admin,
    manages_department,
)
from .serializers import (
    CustomerSerializer,
    DepartmentSerializer,
    EmployeeSerializer,
    PositionSerializer,
    ProjectContractSerializer,
    ProjectSerializer,
    TaskAssignmentSerializer,
    TaskAssignmentStatusSerializer,
    TaskSerializer,
)


class CustomerViewSet(ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Customer.objects.all()
        if is_admin(self.request.user):
            return queryset
        return queryset.filter(user=self.request.user)


class DepartmentViewSet(ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Department.objects.all()
        if is_admin(self.request.user):
            return queryset
        return queryset.filter(manager=self.request.user)


class PositionViewSet(ModelViewSet):
    queryset = Position.objects.all()
    serializer_class = PositionSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Position.objects.all()
        if is_admin(self.request.user):
            return queryset
        return queryset.none()


class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Employee.objects.select_related("department", "position", "user")
        if is_admin(self.request.user):
            return queryset
        return queryset.filter(
            Q(user=self.request.user) | Q(department__manager=self.request.user)
        ).distinct()


class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Project.objects.select_related("customer")
        user = self.request.user
        if is_admin(user) or manages_department(user):
            return queryset
        return queryset.filter(
            Q(customer__user=user) | Q(contracts__employee__user=user)
        ).distinct()


class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = Task.objects.select_related("project", "project__customer")
        user = self.request.user
        if is_admin(user) or manages_department(user):
            return queryset
        return queryset.filter(
            Q(project__customer__user=user)
            | Q(assignments__contract__employee__user=user)
        ).distinct()


class ProjectContractViewSet(ModelViewSet):
    queryset = ProjectContract.objects.all()
    serializer_class = ProjectContractSerializer
    permission_classes = (ReadOnlyOrAdminPermission,)

    def get_queryset(self):
        queryset = ProjectContract.objects.select_related(
            "project",
            "project__customer",
            "employee",
            "employee__department",
            "employee__position",
            "employee__user",
        )
        user = self.request.user
        if is_admin(user):
            return queryset
        return queryset.filter(
            Q(employee__user=user) | Q(employee__department__manager=user)
        ).distinct()


class TaskAssignmentViewSet(ModelViewSet):
    queryset = TaskAssignment.objects.all()
    permission_classes = (TaskAssignmentPermission,)

    def get_queryset(self):
        queryset = TaskAssignment.objects.select_related(
            "task",
            "task__project",
            "contract",
            "contract__project",
            "contract__employee",
            "contract__employee__department",
            "contract__employee__position",
            "contract__employee__user",
        )
        user = self.request.user
        if is_admin(user):
            return queryset
        return queryset.filter(
            Q(contract__employee__user=user)
            | Q(contract__employee__department__manager=user)
        ).distinct()

    def get_serializer_class(self):
        if is_admin(self.request.user):
            return TaskAssignmentSerializer
        if self.request.method == "PATCH":
            return TaskAssignmentStatusSerializer
        return TaskAssignmentSerializer

    def partial_update(self, request, *args, **kwargs):
        if not is_admin(request.user) and set(request.data) != {"status"}:
            return Response(
                {"detail": "Сотрудник может изменить только поле status."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return super().partial_update(request, *args, **kwargs)
