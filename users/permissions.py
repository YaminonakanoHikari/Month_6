from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsModerator(BasePermission):
    """
    Разрешает доступ модератору (is_staff=True) для просмотра, изменения и удаления.
    Но запрет на создание (POST).
    """

    def has_permission(self, request, view):
        # Модератор должен быть staff
        if not (request.user and request.user.is_authenticated and request.user.is_staff):
            return False
        
        # Запрещаем POST
        if request.method == "POST":
            return False
        
        return True

    def has_object_permission(self, request, view, obj):
        # Такая же логика, но на уровне объекта
        if not (request.user and request.user.is_authenticated and request.user.is_staff):
            return False
        
        if request.method == "POST":
            return False
        
        # Модератор может просматривать, изменять и удалять чужие продукты
        return request.method in ["GET", "PUT", "PATCH", "DELETE"]
