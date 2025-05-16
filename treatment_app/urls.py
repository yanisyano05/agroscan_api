from django.urls import path
from .views import TreatmentListView, TreatmentByDiseaseView

urlpatterns = [
    path('', TreatmentListView.as_view(), name='treatment-list'),
    path('disease/<int:disease_id>/', TreatmentByDiseaseView.as_view(), name='treatments-by-disease'),
]
