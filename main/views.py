# from django.shortcuts import render
from http.client import HTTPResponse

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


products = [
    Product(0, "First-product", "First-product", "Very good product"),
    Product(1, "Second-product", "Second-product", "Very good product"),
    Product(2, "Third-product", "Third-product", "Very good product"),
]
items = []


@crsf_exempt
def postView(request: HttpRequest):
    const = '''
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <form method="post">
        <input type="text" name="samleText" id="samleText" placeholder="Enter text">
        <button type="submit">Add</button>
        <ul>


    </form>
    '''
    if request.method == "POST":
        item = request.POST.get("sampleText", None)
        if item is not None:
            items.append(item)
    for item in items:
        content += f"<li>{item}</li>"

    content += """

     </ul>
</body>
</html>
    """
    return HttpResponse(content)


def index(request):
    return HttpResponse(f"""
        <h1>Hello, World!<h1>
    """)


def getPerson(request, name, surname):
    return HttpResponse(f"""
        <h1>Name: {name}, Surname: {surname}<h1>
    """)


def get_product_id(request, id: int = - 1):
    if id > len(products):
        return HttpResponse('<h1 style="color: red;">Product not found<h1>')
    return HttpResponse(str(products[id]))


def get_roduct_by_slug(request, slug: str = "default-slug"):
    res = HttpResponse("")
    for item in products:
        if item.slug == slug:
            res.content = str(item)
            res.status_code = 200
            res.headers["Product-Info"] = "text/html"

    return HttpResponseNotFound('<h1 style="color: red;">Product not found</h1>')

def get_request_info(request:HttpResponse):
    request_info = f"""
    <ul>
    <li> Host: {request.get_host()}</li>
    <li> Port : {request.get_port()}</li>
    <li> Path : {request.get_path}</li>
    <li> PathInfo : {request.path_info()}</li>
    <li> GET: </li>
        <ul>
    """

    for key, value in request.GET.items():
        request_info += f"<li> {key}: {value}</li>"
    request_info+= "</ul></ul>"
    print(request_info)
    return HttpResponse(request_info)