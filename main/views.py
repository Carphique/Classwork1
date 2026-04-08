#from django.shortcuts import render

# Create your views here.
from django.http import *
from django.shortcuts import render
from django.views.decorators.csrf import crsf_exempt

class Product:
    id: int
    slug: str
    name: str
    description: str
    def __init__(self, id, slug, name, description):
        self.id = id
        self.slug = slug
        self.name = name
        self.description = description

    def __str__(self):
        return f"""
            <h1>{self.name}</h1>
        """
    products = {
        Product(0, "First-product", "First-product", )
    }