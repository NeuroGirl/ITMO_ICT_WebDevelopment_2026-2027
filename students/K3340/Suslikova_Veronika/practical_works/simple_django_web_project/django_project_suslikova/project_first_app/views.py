from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import CarForm, OwnerForm
from .models import Car, Owner


def owner_list(request):
    owners = Owner.objects.order_by("surname", "first_name")
    return render(request, "owner_list.html", {"owners": owners})


def owner_create(request):
    if request.method == "POST":
        form = OwnerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("owner_list")
    else:
        form = OwnerForm()
    return render(request, "owner_form.html", {"form": form})


def owner_detail(request, owner_id):
    owner = get_object_or_404(Owner, pk=owner_id)
    return render(request, "owner.html", {"owner": owner})


class CarListView(ListView):
    model = Car
    template_name = "car_list.html"
    context_object_name = "cars"
    ordering = ("registration_number",)


class CarCreateView(CreateView):
    model = Car
    form_class = CarForm
    template_name = "car_form.html"
    success_url = reverse_lazy("car_list")


class CarDetailView(DetailView):
    model = Car
    template_name = "car_detail.html"
    context_object_name = "car"


class CarUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = "car_form.html"
    success_url = reverse_lazy("car_list")


class CarDeleteView(DeleteView):
    model = Car
    template_name = "car_confirm_delete.html"
    success_url = reverse_lazy("car_list")
