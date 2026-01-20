from django.shortcuts import render

# Create your views here.

from django.views.generic import View
from django.http import JsonResponse
from info.models import Movies
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from json import loads

@method_decorator(csrf_exempt,name="dispatch")
class MovieListView(View):
    
    def get(self,request,*args,**kwargs):

        qs = Movies.objects.all()

        result = [{"id":t.id,"title":t.title,"year":t.year,"genre":t.genre,"language":t.language,"runtime":t.runtime} for t in qs]

        return JsonResponse({"data":result,"status":"OK 200"})
    
    def post(self,request,*args,**kwargs):

        data = loads(request.body)

        Movies.objects.create(**data)
        return JsonResponse({"msg":"created"})
    
@method_decorator(csrf_exempt,name="dispatch")
class MoviesRetrieveUpdateDeleteView(View):

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = Movies.objects.get(id=id)

        result = {"id":qs.id,"title":qs.title,"year":qs.year,"genre":qs.genre,"language":qs.language,"runtime":qs.runtime}
    
        return JsonResponse({"data":result})
    
    
    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        Movies.objects.get(id=id).delete()

        return JsonResponse({"message":"deleted",'status':"200 OK"})
    
    def put(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        data = loads(request.body)

        Movies.objects.filter(id=id).update(**data)

        return JsonResponse({"message":"ok",'status':"200 OK"})