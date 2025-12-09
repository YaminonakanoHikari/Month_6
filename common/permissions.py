from rest_framework.permissions import BasePermission

class IsModerator(BasePermission):
    """
    Модератор:
    - is_staff=True
    - может GET/PUT/PATCH/DELETE чужие продукты
    - НЕ может создавать (POST запрещён)
    """
    def has_permission(self, request, view):
        # запрет на создание
        if request.method == "POST":
            return False  
        return request.user and request.user.is_staff

    def has_object_permission(self, request, view, obj):
        # модератор может менять/удалять чужие товары
        return request.user and request.user.is_staff
