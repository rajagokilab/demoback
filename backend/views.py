# from django.views.generic import View
# from django.http import HttpResponse
# from pathlib import Path

# class FrontendAppView(View):
#     def get(self, request, *args, **kwargs):
#         # Adjust this path to match your project structure
#         build_index = Path(__file__).resolve().parent.parent.parent / "frontend" / "dist" / "index.html"
        
#         # DEBUG: print the path Django is trying to use
#         print("Looking for React build at:", build_index)
        
#         if build_index.exists():
#             with open(build_index, encoding="utf-8") as f:
#                 return HttpResponse(f.read())
#         return HttpResponse("React build not found", status=501)



from django.views.generic import View
from django.http import HttpResponse
from pathlib import Path

class FrontendAppView(View):
    def get(self, request, *args, **kwargs):
        # backend/backend/views.py + frontend/index.html
        build_index = Path(__file__).resolve().parent.parent / "frontend" / "index.html"
        
        print("Looking for React build at:", build_index)
        
        if build_index.exists():
            with open(build_index, encoding="utf-8") as f:
                return HttpResponse(f.read())
        return HttpResponse("React build not found", status=501)

# backend/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    return Response({
        "message": "Welcome to the SecondHandBike API",
        "endpoints": {
            "bikes": "/api/bikes/",
            "sell": "/api/sell/valuation/",
            # "payments": "/api/payments/",
            "users": "/api/users/",
            "contact": "/api/contact/"
        }
    })
