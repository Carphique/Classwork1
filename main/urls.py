from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="start_page"),
    path('person', views.getPerson, kwargs={"name":"Joe", "surname":"Due"}, name="get_person"),
    path('product/<int:id>', views.get_product_id, name="product_by_id"),
    path('product/<slug:slug>', views.get_product_by_slug, name="product_by_slug"),
    path('request', views.get_request_info, name="request_info"),
    path('post', views.postView, name="form_example")

]