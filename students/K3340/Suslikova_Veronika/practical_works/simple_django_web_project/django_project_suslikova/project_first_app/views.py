from django.shortcuts import get_object_or_404, render

from .models import Owner


def owner_detail(request, owner_id):
    owner = get_object_or_404(Owner, pk=owner_id)
    return render(request, "owner.html", {"owner": owner})
