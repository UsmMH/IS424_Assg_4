from django.http import HttpResponse

tax_rate = 0.15


def home(request):
    return HttpResponse("<h1>This is a site to calculate tax.</h1>")


def calculate_tax(request, number):
    total = number * (1 + tax_rate)
    return HttpResponse(
        f"<h1>Price After Tax</h1>"
        f"<p>Original price: {number}</p>"
        f"<p>Tax rate: {int(tax_rate * 100)}%</p>"
        f"<p>Total price after tax: {total:.2f}</p>"
    )


def show_taxrate(request):
    return HttpResponse(f"<h1>{int(tax_rate * 100)}%</h1>")
