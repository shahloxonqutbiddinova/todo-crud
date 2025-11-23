from django.shortcuts import render
from django.views import View
from django.views.generic import ListView, DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView
from django.urls import reverse_lazy

from .models import Product


class ProductListView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = "products"
    paginate_by = 5

    def get_queryset(self):
        data = super().get_queryset()
        search = self.request.GET.get("q")
        if search:
            data = data.filter(name__contains = search)

        return data

#    def get_context_data(self, **kwargs):
#       data = super().get_context_data(**kwargs)
#        data['category'] = Category.objects.all()
#
#       return data


class SingleProductView(DetailView):
    model = Product
    template_name = 'detail.html'
    context_object_name = 'product'

class UpdateProductView(UpdateView):
    model = Product
    template_name = 'update.html'
    context_object_name = 'product'
    fields = ['name', 'image', 'desc', 'price']
    success_url = reverse_lazy("list-product")


class CreateProductView(CreateView):
    model = Product
    template_name = 'create.html'
    context_object_name = 'product'
    fields = ['name', 'image', 'desc', 'price']
    success_url = reverse_lazy("list-product")



class DeleteProductView(DeleteView):
    model = Product
    template_name = 'delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy("list-product")
