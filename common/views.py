from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Sponsor
from .serializers import SponsorSerializer



def index(request):
    return render(request, "index.html")

class SponsorListAPIView(APIView):
    def get(self, request):
        sponsors = Sponsor.objects.all()
        return Response(SponsorSerializer(sponsors, many=True).data)


class SponsorDetailAPIView(APIView):
    def get(self, request, pk):
        sponsor = Sponsor.objects.get(pk=pk)
        return Response(SponsorSerializer(sponsor).data)


class SponsorCreateAPIView(APIView):
    def post(self, request):
        sponsor = Sponsor.objects.create(**request.data)
        return Response(SponsorSerializer(sponsor).data)


class SponsorUpdateAPIView(APIView):
    def put(self, request, pk):
        sponsor = Sponsor.objects.get(pk=pk)
        sponsor.name = request.data.get("name")
        sponsor.logo = request.data.get("logo")
        sponsor.save()
        return Response(SponsorSerializer(sponsor).data)


class SponsorDeleteAPIView(APIView):
    def delete(self, request, pk):
        sponsor = Sponsor.objects.get(pk=pk)
        sponsor.delete()
        return Response({"message": "Sponsor deleted"})
