from django.http import HttpRequest


class FormMethodMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest):

        if request.method != "POST":
            return self.get_response(request)

        new_method = request.POST.get("_method")
        new_method = new_method if new_method is None else new_method.upper()

        if new_method is not None and new_method in ["PUT", "PATCH", "DELETE"]:
            request.method = new_method

            # necessário pois com DELETE o django espera o token em outro lugar
            csrf_token = request.POST.get("csrfmiddlewaretoken")
            request.META["HTTP_X_CSRFTOKEN"] = csrf_token

        return self.get_response(request)
